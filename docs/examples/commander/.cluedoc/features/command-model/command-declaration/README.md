---
title: Command Declaration
sources:
  - lib/command.js
---

```mermaid
flowchart TD
    NEW["a new command<br/>name and argument signature"] --> HOW{"who makes it?"}
    HOW -- "the parent makes it" --> COPY["copy the settings of the parent"]
    HOW -- "the author makes it alone" --> NOCOPY["keep its own settings"]
    COPY --> REG["register it on the parent"]
    NOCOPY --> REG
    REG --> CHECK{"name or alias<br/>already used?"}
    CHECK -- yes --> FAIL["error at declaration time"]
    CHECK -- no --> TREE["the command is part of the tree"]
```

## Abstract

Command declaration is how an author builds the command tree. The author makes a [command](../../../terms/command/README.md), gives it a name and its arguments, and attaches it to a parent. A command that the parent makes gets a copy of some parent settings. Commander checks that each name and alias is unique among the children of one parent.

## Introduction

The parse needs a tree before it can start. The author builds this tree in code, one command at a time. Each new command becomes a [subcommand](../../../terms/command/subcommand/README.md) of the command that it is attached to. The top of the tree is the [root command](../../../terms/command/root-command/README.md), which represents the full program.

Two questions have rules. First, which settings does a new subcommand get from its parent? Second, how does Commander keep the names in the tree unique? This paper answers both questions.

## Related Work

- Parent: [Command Model](../README.md) — the parts of the command model and how they work together.
- Next step: [Dispatch](../dispatch/README.md) — how a parse uses the names and aliases that this paper declares.
- A declaration that makes a separate program: [External Subcommands](../external-subcommands/README.md).
- The argument signature in a declaration: [Positional Arguments](../../positional-arguments/README.md).
- The rule that pass-through options need positional options on the parent: [Positional Rules](../../option-parsing/positional-rules/README.md).

## Description

**Two ways to attach a command.** A command can join a parent in two ways:

1. The parent makes the subcommand and attaches it. In this case, the subcommand gets a copy of the settings of the parent.
2. The author makes the command alone and then attaches it to the parent. In this case, Commander does not copy the settings. The command must have a name before the attach.

The first way can also take the argument signature in the same text as the name. For example, the text "clone, a required source, an optional destination" declares a name and two arguments. If the declaration also has a description in the same step, the subcommand is an external subcommand. An author can change the factory that makes new subcommands. Then each subcommand that the parent makes is of a custom kind.

**The copied settings.** When the parent makes the subcommand, Commander copies these settings from the parent:

| Group | Settings |
|---|---|
| Output | The output functions and the error display functions |
| Help | The help option, the help command, and the help configuration |
| Errors | The exit override, help after errors, and suggestions after errors |
| Parse | Positional options, extra operands, the combined short option rule, and the storage mode of option values |

Commander copies the settings only one time, at the attach. A later change on the parent does not go to a subcommand that already exists. Thus, the author sets the shared settings on the root command first, and then declares the subcommands.

```mermaid
sequenceDiagram
    participant R as root command
    participant S as new subcommand
    R->>R: the author sets the shared settings
    R->>S: make and attach
    R->>S: copy the settings
    Note over R,S: a later change on the root command does not reach S
```

**Names and aliases.** Each command has one name and zero or more aliases. An alias lets a long name have a short form. These rules apply when the author adds a name or an alias:

- Two subcommands of one parent must not share a name or an alias. If they do, Commander stops with an error that names the existing command.
- An alias must not be the same as the name of its own command.
- An alias must not be the same as a name or an alias of a different subcommand of the same parent.

These errors occur at declaration time, before any parse. Thus, a program with an ambiguous tree does not start.

**Flags on the attach.** The attach step can also set two flags:

- *Default command.* The parent sends control to this subcommand when no [operand](../../../terms/operand/README.md) names a different subcommand.
- *Hidden.* The help screen does not show this subcommand. The subcommand still runs when the user names it.

When the author attaches a command that was made alone, Commander also checks the pass-through rule. A subcommand with pass-through options needs a parent with positional options. If the parent does not have them, Commander reports an error.

## Conclusion

Command declaration builds the tree. A subcommand that the parent makes gets a copy of the parent settings at that time. Names and aliases are unique among siblings, and Commander checks this at declaration time. Next, read [Dispatch](../dispatch/README.md) to see how a parse uses these names to select a command.
