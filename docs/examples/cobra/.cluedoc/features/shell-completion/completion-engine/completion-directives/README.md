---
title: Completion Directives
sources:
  - completions.go
  - shell_completions.go
---

```mermaid
flowchart LR
    C["candidates"] --> OUT["answer to the script"]
    D["directive: a set of instructions
    for example no space + no file completion"] --> OUT
    OUT --> SH["the shell shows the candidates
    as the directive tells"]
```

## Abstract

A directive is a set of instructions that the completion engine returns with the candidates. It tells the shell how to use the candidates: for example, not to add a space, not to complete file names, or to keep the order. The engine writes the directive as a number on the last line of its answer. Each command can set a default directive, which applies to the command and to the commands below it.

## Introduction

A list of candidates is not always enough for the shell. For example, if the engine has no candidates, the shell must know if it can complete file names instead. If a candidate ends with a separator, the shell must not add a space after it. If the candidates are in a useful order, the shell must not sort them.

A directive gives the shell this information. Each directive is one instruction, and the engine can combine many instructions in one number. The completion script reads the number and changes the behavior of the shell.

## Related Work

- Parent: [Completion Engine](../README.md) shows where the directive goes in the answer.
- [Candidate Selection](../candidate-selection/README.md) shows which directive goes with each type of word.
- [Completion Scripts](../../completion-scripts/README.md) shows the scripts that read the directive.

## Description

**The directives.** The engine supplies the directives in the table that follows. Each directive except "Default" is one bit of the number, so the engine can combine them.

| Directive | The shell does this |
|---|---|
| Default | It uses its default behavior, for example file completion when there are no candidates. |
| Error | It ignores the candidates. |
| No space | It does not add a space after the completed word. |
| No file completion | It does not complete file names when there are no candidates. |
| Filter file extensions | It completes only files. The candidates are the permitted extensions. |
| Filter directories | It completes only directory names. A candidate, if any, is the directory in which it looks. |
| Keep order | It keeps the order of the candidates and does not sort them. |

The engine writes the directive as a colon and a number, on the last line of its answer. It also writes the names of the directives to the error stream, for debug.

**Directives that the engine sets.** The engine sets some directives itself:

- For flag names, it sets "No file completion".
- When the command has visible subcommands or permitted values, it sets "No file completion".
- For a flag with a list of file extensions, it sets "Filter file extensions".
- For a flag that the author marks as a directory, it sets "Filter directories".
- When the user set the help flag or the version flag, it sets "No file completion".

In other cases, a completion function returns its own directive, and the engine uses that directive.

```mermaid
flowchart TD
    W["type of word"] --> FN{"flag name?"}
    FN -->|"yes"| NF["No file completion"]
    FN -->|"no"| MK{"flag with a file or directory mark?"}
    MK -->|"yes"| FF["Filter file extensions or Filter directories"]
    MK -->|"no"| DEF["default directive of the command"]
    DEF --> CF{"completion function?"}
    CF -->|"yes"| OWN["the directive of the function"]
    CF -->|"no"| KEEP["keep the directive"]
```

**The default directive of a command.** The author can set a default directive on a command. The engine uses it for flag values and other words, before a completion function can change it. To find the default directive, the engine starts at the [target command](../../../../terms/target-command/README.md) and goes up to the [root command](../../../../terms/root-command/README.md). It uses the first default directive that it finds. If no command sets one, the default directive is "Default". Thus, an author can turn off file completion for the full program with one setting on the root command.

```mermaid
flowchart TD
    ROOT["root: default directive is No file completion"] --> MID["server: sets nothing"]
    MID --> LEAF["start: uses No file completion"]
```

**Marks on flags.** The author can mark a flag instead of a completion function that returns a filter directive. A file mark gives a list of extensions, and the engine sets "Filter file extensions". A directory mark sets "Filter directories", and it can name the directory in which the shell looks. A file mark with no extensions has no effect, because file completion is the default behavior.

## Conclusion

A directive tells the shell how to use the candidates. The engine combines the directives in one number and writes it on the last line of its answer. A command can set a default directive, and the commands below it use it. To see which candidates go with the directive, read [Candidate Selection](../candidate-selection/README.md).
