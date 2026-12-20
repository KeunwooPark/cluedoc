---
title: Help Text
sources:
  - command.go
---

```mermaid
flowchart TD
    HP["help page"] --> DESC["long description
    (or short description)"]
    HP --> UT["usage text"]
    UT --> S1["usage lines"]
    UT --> S2["aliases and examples"]
    UT --> S3["list of commands"]
    UT --> S4["Flags and Global Flags"]
    UT --> S5["help topics"]
```

## Abstract

Cobra makes two related texts for each command from the data of the command. The *usage text* is a short summary of how to call the command. The *help page* is the description of the command, followed by the usage text. The framework shows the help page when the user asks for help, and the usage text after an error. This paper describes the sections of each text and where the framework writes it.

## Introduction

A user who makes a mistake needs a short reminder of the correct form. A user who asks for help needs the full explanation. Thus, Cobra makes two texts and not one. The help page contains the usage text, so the two texts always agree. Each section of the usage text comes from data that the command already has: its name, its aliases, its examples, its children, and its [flags](../../../terms/flag/README.md). A section shows only when it has content. Thus, the text of a small command stays short.

## Related Work

- Parent: [Help & Usage](../README.md) shows how the texts, the entry points, and the generator work together.
- [Help Command and Flags](../help-command-and-flags/README.md) shows how the user asks for the help page.
- [Template Customization](../template-customization/README.md) shows how the author changes the sections that this paper describes.
- [Command Visibility and Groups](../../command-tree/command-visibility-and-groups/README.md) shows which children the list of commands shows, and under which titles.
- [Flag Scopes](../../flag-handling/flag-scopes/README.md) shows which flags go into each list of flags.
- [Error Reporting](../../execution-and-dispatch/error-reporting/README.md) shows when an error causes the usage text and when the author silences it.

## Description

### The usage text

The usage text has the sections in the diagram that follows. The framework shows each section only when it has content.

```
Usage:
  app server [flags]             <- usage line, if the command is runnable
  app server [command]           <- if the command has visible children

Aliases:                         <- name and aliases
Examples:                        <- examples from the author

Available Commands:              <- visible children, with short descriptions
  start       Start the server      (or one section for each command group,
  stop        Stop the server        then "Additional Commands")

Flags:                           <- declared flags
Global Flags:                    <- inherited flags
Additional help topics:          <- help topics, by their full path

Use "app server [command] --help" for more information about a command.
```

The usage line contains the path of the command. If the command has visible flags, the framework adds a flags marker to the line. The author can turn off this marker for one command. The framework aligns the names in the list of commands in columns. It uses the width of the longest child name, which the [Command Tree](../../command-tree/README.md) records. The list of commands also shows the help command, which the framework adds. The last line shows only when the command has visible children.

### The two lists of flags

The usage text shows the flags of a command in two lists:

- The "Flags" list shows each [local flag](../../../terms/flag/local-flag/README.md) and each [persistent flag](../../../terms/flag/persistent-flag/README.md) that the command declares.
- The "Global Flags" list shows each [inherited flag](../../../terms/flag/persistent-flag/inherited-flag/README.md).

Thus, one persistent flag shows under "Flags" on its own command, and under "Global Flags" on each command below. Before the framework fills the lists, it merges the persistent flags of the ancestors into the command. Hidden flags do not show in either list.

### The help page

The help page starts with the long description of the command. If the command has no long description, the page starts with the short description. Then the page contains the full usage text. But the page has the usage text only if the command is runnable or has subcommands. Thus, a help topic shows only its description.

```mermaid
flowchart LR
    D{"long description?"} -->|"yes"| L["long description"]
    D -->|"no"| S["short description"]
    L --> Q{"runnable, or has subcommands?"}
    S --> Q
    Q -->|"yes"| U["add the usage text"]
    Q -->|"no"| E["end"]
```

### When the framework shows each text

The framework shows the help page in three conditions:

- The user sets the help flag on a command.
- The user runs the help command with the path to a command.
- The user runs a command that is not runnable.

The framework shows the usage text of the [target command](../../../terms/target-command/README.md) after an error in its [run sequence](../../../terms/run-sequence/README.md) or in its flags. The author can silence the usage text. If dispatch cannot find a command, the framework does not show the usage text. It shows one line that tells the user to ask for help.

### Output streams

The texts go to different streams:

| Text | Stream |
|---|---|
| Help page | the output stream (by default, the standard output) |
| Version text | the output stream (by default, the standard output) |
| Usage text | the output stream if the author sets one, otherwise the error stream |
| Error message | the error stream |

A command uses the stream of its nearest ancestor that sets one. Because the help page goes to the standard output, the user can send it to a different program through a pipe.

## Conclusion

The usage text is a short summary, and the help page is the description plus that summary. Both come from the current data of the command, and each section shows only when it has content. The "Flags" list shows what the command declares, and the "Global Flags" list shows what it inherits. To see how the user asks for these texts, read [Help Command and Flags](../help-command-and-flags/README.md).
