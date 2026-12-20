---
title: Command Visibility and Groups
sources:
  - command.go
  - cobra.go
---

```mermaid
flowchart TD
    CH["children of a command"] --> Q1{"Hidden or deprecated?"}
    Q1 -->|"yes"| OUT["not listed
    (but it still operates)"]
    Q1 -->|"no"| Q2{"Runnable, or has
    visible children?"}
    Q2 -->|"yes"| CMDS["list of commands
    (by group, or 'Available Commands')"]
    Q2 -->|"no"| Q3{"Are all its children
    help topics too?"}
    Q3 -->|"yes"| TOP["Additional help topics"]
    Q3 -->|"no"| OUT
```

## Abstract

Help shows the children of a command as a list. This paper gives the rules for that list. It tells which children help shows, in which order, and under which titles. A child can be hidden, deprecated, a member of a *command group*, or a *help topic*. Each of these properties changes where the child shows, or if it shows at all.

## Introduction

A large program can have many commands. Some of them are for internal use, some are old, and some only hold documentation. If help shows all of them in one flat list, the user cannot find the important commands. Cobra lets the author control the list. The author can hide a command, mark it as deprecated, or put it in a titled group. The framework keeps hidden commands operational, so a script that uses them does not break.

## Related Work

- Parent: [Command Tree](../README.md) describes the structure whose children this list shows.
- [Command Names](../command-names/README.md) shows the names and aliases that the list displays.
- [Help Text](../../help-and-usage/help-text/README.md) shows the full help page that contains this list.
- [Help Command and Flags](../../help-and-usage/help-command-and-flags/README.md) shows the help command, which also can go into a group.
- [Candidate Selection](../../shell-completion/completion-engine/candidate-selection/README.md) shows that shell completion also skips hidden and deprecated commands.

## Description

### Visible commands

A child shows in the list of commands only if all of these conditions are true:

- It is not hidden.
- It is not deprecated.
- It is runnable, or it has one or more visible children.

The help command is an exception. Help lists it, although the framework adds it automatically. If a command has no visible children, help shows no list of commands for it.

### Hidden and deprecated commands

A *hidden* command operates in the usual way, but help and shell completion do not show it. A *deprecated* command has a deprecation message. Help does not show it either. When the user runs a deprecated command, the framework shows a warning with that message, and then the command runs. Thus, an author can retire a command slowly. The command stays available for old scripts, but new users do not see it.

```mermaid
flowchart LR
    H["hidden command"] --> R1["runs: yes"]
    H --> L1["in help: no"]
    D["deprecated command"] --> R2["runs: yes, with a warning"]
    D --> L2["in help: no"]
```

### The order of the list

By default, the framework sorts the children of each command by name. The author can turn off this sort for the full program. Then the children stay in the order that the author added them. Help aligns the names in a column. The width of the column comes from the longest name among the children.

### Command groups

A parent can define *command groups*. Each group has an identifier and a title, for example "Management Commands". A child refers to one group by its identifier. Then help shows the list in sections:

1. One section for each group, in the order that the parent defined the groups. Each section shows the children that refer to that group.
2. One last section with the title "Additional Commands". It shows the visible children that refer to no group. Help omits this section if all visible children have a group.

Help shows the title of each group, also when no visible child refers to it. If a parent defines no groups, help shows one section with the title "Available Commands". The author can also put the help command and the completion command into a group of the [root command](../../../terms/root-command/README.md).

```mermaid
flowchart LR
    subgraph LIST ["List of commands in help"]
    G1["Management Commands"]
    G1 --> s1["node"]
    G1 --> s2["volume"]
    G2["Additional Commands"]
    G2 --> s3["config"]
    G2 --> s4["server"]
    end
```

**A group that does not exist.** A child can refer to a group that its parent does not define. The framework checks all groups of the tree when the program starts to run. If it finds such a child, the program stops immediately with an error. The error names the group and the command path of the child. Thus, the author finds the mistake at the first run, not when a user asks for help.

### Help topics

A *help topic* is a command that holds only documentation. A command is a help topic if all of these conditions are true:

- It is not runnable.
- It is not hidden and not deprecated.
- All its children are also help topics, or it has no children.

Help shows the help topics in a separate section, "Additional help topics", with their full command paths. They do not show in the list of commands. A command that is not runnable and has only hidden children is neither visible nor a help topic. Thus, help does not show it at all.

## Conclusion

The list of commands in help shows only the children that a user needs. Hidden and deprecated children operate but do not show. The framework sorts the list by name, unless the author turns the sort off. Command groups divide the list into titled sections, and a wrong group stops the program at its first run. Help topics show in their own section. To see the full help page around this list, read [Help Text](../../help-and-usage/help-text/README.md).
