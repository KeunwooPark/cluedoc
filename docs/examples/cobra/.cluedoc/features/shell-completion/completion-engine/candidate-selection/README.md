---
title: Candidate Selection
sources:
  - completions.go
  - shell_completions.go
  - flag_groups.go
---

```mermaid
flowchart TD
    REQ["partial word"] --> H{"Did the user set the help flag or the version flag?"}
    H -->|"yes"| NONE["no candidates"]
    H -->|"no"| WHERE{"Which type of word?"}
    WHERE -->|"flag value"| FV["file filters, or the
    completion function of the flag"]
    WHERE -->|"flag name"| FN["required flags first,
    else all flags that are not set"]
    WHERE -->|"other word"| OW["subcommand names, required flags,
    permitted values, or the
    completion function of the command"]
```

## Abstract

Candidate selection is the step where the completion engine decides what the user can type next. The engine first finds the type of the partial word: a flag value, a flag name, or another word. Then it applies the rules for that type. The author can add a completion function to a flag or to a command, to give candidates that the program calculates at run time.

## Introduction

The same partial word can need very different candidates. After a flag that takes a file, the user wants file names. After a dash, the user wants flag names. In other positions, the user wants a subcommand name or a positional argument. Thus, the engine must know the position of the partial word before it can select candidates.

The engine also follows the rules of the program. It does not suggest a flag that the user already set, and it suggests required flags first. It also uses the flag groups, so that it does not suggest a flag that a rule forbids.

## Related Work

- Parent: [Completion Engine](../README.md) shows the full flow of one completion request.
- [Completion Directives](../completion-directives/README.md) shows the directive that goes with each set of candidates.
- [Active Help](../active-help/README.md) shows the messages that a completion function can add.
- [Flag Constraints](../../../flag-handling/flag-constraints/README.md) shows the required flags and flag groups that change the flag candidates.
- [Argument Validation](../../../argument-validation/README.md) shows the list of permitted values.
- [Command Visibility and Groups](../../../command-tree/command-visibility-and-groups/README.md) shows which subcommands are visible.

## Description

**Find the type of word.** The engine looks at the partial word and at the word before it:

- If the partial word is a flag with an equals sign, the user completes the value of that flag.
- If the word before is a flag that needs a value, the user completes the value of that flag. For a group of short names, the last letter names the flag.
- If the partial word starts with a dash and has no equals sign, the user completes a flag name.
- In all other cases, the user completes another word.

If the word before is a true-or-false switch, it takes no value, so the partial word is another word. If the command does not know the flag, the engine returns an error and no candidates. If the user set the help flag or the version flag, the engine returns no candidates and no file names.

**Flag values.** The engine selects the candidates for a flag value in this order:

1. If the author marks the flag with a list of file extensions, the shell completes only files with these extensions.
2. If the author marks the flag as a directory, the shell completes only directory names. The mark can also give one directory in which the shell looks.
3. Otherwise, the engine calls the completion function that the author registered for the flag.

If the flag has no mark and no completion function, the shell uses its default behavior, for example file completion.

**Flag names.** The engine suggests flag names with these rules:

- If the command has required flags that the user did not set, the engine suggests only these flags.
- Otherwise, it suggests all flags that the user did not set. These are the flags that the command declares and its [inherited flags](../../../../terms/flag/persistent-flag/inherited-flag/README.md).
- A flag that accepts many values stays in the list, also after the user set it.
- Hidden flags and deprecated flags do not show.
- The engine suggests the full name and the short name of each flag. It does not suggest the form with an equals sign.

Before it selects flag names, the engine applies the flag groups for this request only:

| Flag group | If the user set... | The engine... |
|---|---|---|
| Required together | one flag of the group | treats the other flags as required, so they come first |
| One required | no flag of the group | treats all flags of the group as required |
| Mutually exclusive | one flag of the group | hides the other flags of the group |

If a command turns off flag parsing, the engine still suggests the flags that it knows. Then it also calls the completion function of the command.

**Other words.** For another word, the engine collects candidates from several sources:

1. **Subcommand names.** It suggests the visible subcommands and the help command. It does this only if the user typed no positional argument and no [local flag](../../../../terms/flag/local-flag/README.md) yet. If the root command turns on traverse children, a local flag does not stop these names.
2. **Required flags.** It suggests the required flags that the user did not set, also without a dash.
3. **Permitted values.** If the command has a list of permitted values, the engine suggests them, but only for the first positional argument. If no candidate matches, it tries the argument aliases of the command. Then it stops, and it does not call a completion function.
4. **Completion function.** If the command has no list of permitted values, the engine calls the completion function of the command. This function can calculate candidates from the current state of the system.

```mermaid
flowchart TD
    O["other word"] --> A{"no positional argument and no local flag yet?"}
    A -->|"yes"| SUB["add subcommand names"]
    A -->|"no"| RF
    SUB --> RF["add required flags that are not set"]
    RF --> PV{"Does the command have permitted values?"}
    PV -->|"yes"| VAL["add permitted values for the first argument, then stop"]
    PV -->|"no"| FN["call the completion function of the command, if any"]
```

**Completion functions.** A completion function gets the target command, the positional arguments, and the partial word. It returns candidates and a directive. The framework supplies two ready functions: one gives a fixed list, and one gives no candidates and no file names. A command can have a list of permitted values or a completion function, but not both.

**Descriptions.** A subcommand candidate carries the short description of the command. A flag candidate carries the usage text of the flag. A completion function can also add a description to each candidate.

## Conclusion

The engine first finds the type of the partial word, and then applies one set of rules. Flag values come from file filters or a completion function. Flag names respect required flags and flag groups. Other words come from subcommands, permitted values, or a completion function. To see what the shell does with the candidates, read [Completion Directives](../completion-directives/README.md).
