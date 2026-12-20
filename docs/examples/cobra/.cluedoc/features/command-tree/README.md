---
title: Command Tree
sources:
  - command.go
  - cobra.go
---

```mermaid
flowchart TD
    R["app (root command)"]
    R --> A["server"]
    R --> B["config"]
    A --> A1["start"]
    A --> A2["stop"]
    B --> B1["get"]
    B --> B2["set"]
    NAMES["Command Names:
    which word selects a node"] -.-> A
    VIS["Command Visibility and Groups:
    which nodes help shows, and where"] -.-> B
    INH["Inherited Settings:
    what a node takes from its ancestors"] -.-> A1
```

## Abstract

The command tree is the central structure of each Cobra program. A program is one [root command](../../terms/root-command/README.md), and subcommands are below it, to any depth. Each node in the tree is the same type of object: a command. All services of the framework walk this one tree. This paper describes the parts of the tree and how they work together. Its child papers describe the rules of each part.

## Introduction

Most modern command-line tools do many different tasks. For example, a version-control tool can clone, commit, and push. To use these tools, the user types a path of words: the program name, a command, and possibly a subcommand. A tree is the natural model for this path, because each word selects one branch.

Cobra makes this tree the main object that the author builds. The author does not make a flat list of command names. Instead, the author makes commands and attaches each command to a parent. The root command and the other commands are the same type of node. Thus, the design is the same for a tool with one action and for a tool with hundreds of actions.

## Related Work

- Parent: [Cobra](../../README.md) gives the overview of the framework.
- Child: [Command Names](./command-names/README.md) shows how a typed word matches the name or an alias of a command.
- Child: [Command Visibility and Groups](./command-visibility-and-groups/README.md) shows which commands help lists, in which order, and under which titles.
- Child: [Inherited Settings](./inherited-settings/README.md) shows the settings that a command takes from its nearest ancestor.
- [Execution & Dispatch](../execution-and-dispatch/README.md) shows how the dispatcher walks the tree to find the [target command](../../terms/target-command/README.md).
- [Help & Usage](../help-and-usage/README.md) shows how the shape of the tree becomes the list of commands in help.
- [Flag Handling](../flag-handling/README.md) shows how [flags](../../terms/flag/README.md) attach to commands and go down the branches.
- [Shell Completion](../shell-completion/README.md) shows how the shell completes command names from the tree.

## Description

### One type of node

Each node is a command. A command has a name, short and long descriptions, flags, and an optional main action. It also has links to its parent and to its children. Thus, from each node, the framework can go up to the root or down to a leaf. The author attaches children to a parent, and can also remove them. A command cannot be a child of itself.

```mermaid
flowchart TD
    subgraph NODE ["One node"]
    N["command:
    name and aliases
    descriptions
    flags
    main action (optional)
    settings"]
    end
    P["parent"] --> N
    N --> C1["child"]
    N --> C2["child"]
```

### Runnable commands and categories

A command with a main action is *runnable*. A command without a main action only holds its children. If the user runs such a command, the framework shows its help and the list of its children. Usually, the leaf commands do the work. Thus, the middle levels of the tree can be categories only.

### How the services use the tree

The services of the framework read the same tree in different directions:

- Dispatch walks down from the root. At each level, it selects the child whose name matches the next word.
- Help reads one command and its children. It shows the visible children as the list of commands.
- Settings and [persistent flags](../../terms/flag/persistent-flag/README.md) go down. A command looks up through its ancestors when it does not set a value itself.
- Shell completion walks down like dispatch. Then it suggests the names of the children.

```mermaid
flowchart LR
    TREE["command tree"]
    TREE -->|"walk down by name"| D["Execution & Dispatch"]
    TREE -->|"read the children"| H["Help & Usage"]
    TREE -->|"look up to ancestors"| S["settings and persistent flags"]
    TREE -->|"walk down, then list names"| C["Shell Completion"]
```

### The parts of the tree

**Command names.** Each command has a name and can have aliases. Dispatch compares each typed word with these names. The program can make the comparison ignore case, or accept a unique start of a name. [Command Names](./command-names/README.md) gives the matching rules and the display name.

**Visibility and groups.** Not every command shows in help. Hidden and deprecated commands operate, but help does not list them. A parent can also put its children under titled groups. [Command Visibility and Groups](./command-visibility-and-groups/README.md) gives the rules for the list of commands, including the order and the help topics.

**Inherited settings.** A command can take some settings from the commands above it. Examples are the output streams, the help template, and the context of the run. [Inherited Settings](./inherited-settings/README.md) gives the rule of the nearest ancestor and the settings that obey it.

## Conclusion

The command tree is a simple structure. It has one type of node, with links from parent to child. Because the structure is simple, all the services of Cobra operate in the same way: they walk the same tree. Read [Command Names](./command-names/README.md) to see how a word selects a node. Read [Execution & Dispatch](../execution-and-dispatch/README.md) to see the full walk when the program runs.
