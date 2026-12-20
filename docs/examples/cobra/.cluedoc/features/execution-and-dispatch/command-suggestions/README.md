---
title: Command Suggestions
sources:
  - command.go
  - args.go
  - cobra.go
---

```mermaid
flowchart TD
    T["user typed: serer"] --> C{"Is it near a visible command name?"}
    C -->|"edit distance is two or less"| Y["suggest: server"]
    C -->|"the name starts with the word"| Y
    C -->|"the command lists the word"| Y
    C -->|"none of these"| N["unknown command error, no suggestion"]
```

## Abstract

Command suggestions help the user after a typing mistake. When a word does not match a command, the framework compares the word with the names of the visible commands. It adds the near names to the error message, under the question "Did you mean this?". The author can change how near a name must be, add words for a command, or turn off suggestions.

## Introduction

Users often type a command name with a small error, for example "serer" for "server". A bare "unknown command" message tells the user that something is wrong. But it does not tell the user what is correct. A suggestion gives the correct name immediately.

The framework does not run the suggested command automatically. A guess can be wrong, and a wrong command can do damage. Thus, the framework stops with an error and only shows the suggestion.

## Related Work

- Parent: [Execution & Dispatch](../README.md) shows where suggestions occur in the full execution.
- [Command Lookup](../command-lookup/README.md) shows the walk that stops when no child matches.
- [Argument Validation](../../argument-validation/README.md) shows the default argument check and the permitted values rule, which make the errors that carry suggestions.
- [Command Names](../../command-tree/command-names/README.md) shows the list of words for which a command is suggested.
- [Command Visibility and Groups](../../command-tree/command-visibility-and-groups/README.md) shows which commands are hidden or deprecated.
- [Error Reporting](../error-reporting/README.md) shows how the framework shows the error message.

## Description

**When the framework makes suggestions.** Suggestions occur in two errors:

- **Unknown command at the root.** The [root command](../../../terms/root-command/README.md) has subcommands and no argument rule. The first word that remains after lookup matches no child. Then the default argument check fails with an "unknown command" error, and the framework adds suggestions for that word. This check is part of the default walk strategy only. With traverse children, the root command does not make this error.
- **A value that is not permitted.** The "only permitted values" rule fails. Then the framework adds suggestions for the first positional argument, from the children of the command.

A deeper command that has no argument rule accepts an unknown word as a positional argument. Thus, it makes no suggestion. The "no arguments" rule also gives an "unknown command" error, but without suggestions.

**Which names the framework suggests.** The framework examines each child of the command that makes the error. It skips hidden commands, deprecated commands, and the help command. It also skips a child that is not runnable and has no visible children. For each child that is left, it suggests the name if one of these conditions is true:

1. The edit distance between the typed word and the name is small. The framework ignores the difference between upper case and lower case letters.
2. The name starts with the typed word, also without attention to upper case and lower case.
3. The child lists the typed word as a word for which the framework suggests it. The comparison ignores upper case and lower case.

The framework compares the typed word with the name of each child, not with its aliases. If more than one condition is true, a name can show more than one time.

```mermaid
flowchart LR
    W["typed word"] --> F["visible, available children"]
    F --> D["edit distance at the limit or less"]
    F --> P["name starts with the word"]
    F --> L["word is in the suggest-for list"]
    D --> OUT["Did you mean this?
    one name on each line"]
    P --> OUT
    L --> OUT
```

**The distance limit.** The edit distance is the number of letter changes from one word to the other. A change is an insertion, a deletion, or a replacement of one letter. By default, the limit is two changes. The author sets the limit on the command that makes the suggestions, usually the root command. A limit of zero or less means the default.

**The suggest-for list.** A command can list wrong words for which the framework suggests it. Use this list for words that are not near the name, for example an old name of the command. The list does not make the command run. The user still sees an error, with the correct name.

**Turning off suggestions.** The author can turn off suggestions on the command that makes them. Then the error message has no suggestion section. The author can also ask the framework for the suggestions of a word directly, for example to build a custom message.

## Conclusion

Command suggestions change an "unknown command" error into a hint. The framework compares the wrong word with the visible children by edit distance, by prefix, and by the suggest-for lists. It shows the matches but never runs them. Suggestions occur at the root command for an unknown command word, and for values that the permitted values rule rejects. To see how the error reaches the user, read [Error Reporting](../error-reporting/README.md).
