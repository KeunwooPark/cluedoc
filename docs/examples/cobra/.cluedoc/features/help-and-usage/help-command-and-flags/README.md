---
title: Help Command and Flags
sources:
  - command.go
---

```mermaid
flowchart TD
    A["app server --help"] --> P["help page of server"]
    B["app help server"] --> F{"Does the path exist?"}
    F -->|"yes"| P
    F -->|"no"| X["unknown help topic,
    then the usage text of the root"]
    C["app --version"] --> V["app version 1.2.0"]
```

## Abstract

Cobra adds three entry points that let the user ask for documentation. Each command gets a *help flag*. The [root command](../../../terms/root-command/README.md) gets a *help command*, which shows the help page of a different command by its path. A command that has a version gets a *version flag*. The framework adds these entry points as late as possible. Thus, an author who defines an entry point with the same name keeps the definition.

## Introduction

Users expect the same entry points in all command-line programs. A user types "--help" or "-h" after a command, or types "help" and a command path. A user types "--version" to see the version. If each author adds these items by hand, some programs do not have them, and others name them in different ways.

Cobra adds these items automatically, on each command that needs them. But some programs need a different behavior, for example a help command with a different name or a version flag with a different short name. Thus, the framework adds its items only when the author did not define them first.

## Related Work

- Parent: [Help & Usage](../README.md) shows how the texts, the entry points, and the generator work together.
- [Help Text](../help-text/README.md) shows the help page and the usage text that these entry points show.
- [Template Customization](../template-customization/README.md) shows how the author changes the help page and the version text.
- [Command Lookup](../../execution-and-dispatch/command-lookup/README.md) shows the walk that the help command also uses to find a command by its path.
- [Error Reporting](../../execution-and-dispatch/error-reporting/README.md) shows how a help request becomes a result with no error.
- [Command Visibility and Groups](../../command-tree/command-visibility-and-groups/README.md) shows how the author puts the help command in a command group.

## Description

### The help flag

Before a command parses its words, the framework adds a help [flag](../../../terms/flag/README.md) to it. The flag has the full name "help" and the short name "h". It is a true-or-false switch. Its description tells which command it gives help for.

The framework first merges the persistent flags of the ancestors into the command. Then it adds the help flag only if no flag with that name exists. Thus, the author can define a help flag on the command, or as a persistent flag on an ancestor.

When the user sets the help flag, the command stops after the parse. The framework ignores the other flags and does not start the [run sequence](../../../terms/run-sequence/README.md). It shows the help page, and the program reports no error. The framework shows the help page also when errors are silenced. If the author defines a help flag that is not a true-or-false switch, the command stops with an error message.

### The help command

The framework adds the help command to the root command before dispatch. It adds it only if the root command has subcommands. The help command takes the path to a command, for example "help server start". It uses the same walk as dispatch to find that command from the root.

```mermaid
sequenceDiagram
    participant U as user
    participant H as help command
    participant T as command tree
    U->>H: help server start
    H->>T: find "server start" from the root
    T-->>H: command "start"
    H->>H: add the help flag and the version flag to "start"
    H-->>U: help page of "start"
```

Before the help command shows the page, it adds the help flag and the version flag to the command that it found. Thus, these flags show in the page. If the found command has no context, it gets the context of the help command.

The walk stops at the deepest command that matches, as dispatch does. If the walk fails, for example because the first word names no child of the root, the help command shows "Unknown help topic" with the words. Then it shows the usage text of the root command. With no path, the help command shows the help page of the root command.

The help command also completes its own arguments in the shell. It suggests the names of the visible children at each level of the path.

The author can replace the help command with a different command. The author can also give the help command a command group. At each execution, the framework removes the help command and adds it again. Thus, the tree always holds exactly one help command.

### The version flag

A command gets a version flag only if the author gives it a version. The flag has the full name "version". It gets the short name "v" only if no other flag uses that short name.

When the user sets the version flag, the framework writes the version text to the output stream. By default, the text is the command name, the word "version", and the version. Then the command stops, and the main action does not run. The help flag has priority: if the user sets both flags, the framework shows the help page.

### Late addition

The framework adds each entry point at the last possible point. It adds the help flag and the version flag when the command starts. It adds the help command when execution starts at the root. Thus, the author can define these items at any time before execution.

| Entry point | Added to | Condition |
|---|---|---|
| Help flag | each command that runs, or that help shows | no flag named "help" exists |
| Help command | the root command | the root command has subcommands, and the author did not replace it |
| Version flag | each command that runs, or that help shows | the command has a version, and no flag named "version" exists |

## Conclusion

The help flag, the help command, and the version flag give each Cobra program the same entry points. The framework adds them late, so the definition of the author has priority. A help request always shows the help page and reports no error. To see the text that these entry points show, read [Help Text](../help-text/README.md).
