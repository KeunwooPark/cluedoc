---
title: Command
sources:
  - lib/command.js
---

| | Root Command | Subcommand |
|---|---|---|
| Has a parent command | No | Yes |
| How the parse reaches it | The parse starts at it | A word names it, or it is the default command |
| Where its name comes from | The author, or the file name of the main script | The author, always |
| Gets a copy of the settings of the parent | Not applicable | Only if the parent makes it |
| Can be an external program | No | Yes |
| Sends a legacy event to its parent after the action handler | No | Yes |

## Abstract

A command is one node of the command tree: a name with its own options, arguments, subcommands, and action handler.

## Introduction

Every capability of Commander walks the command tree, thus the reader must know what one node is. The word is easy to confuse, because people also use it for the full program or for the code that runs. The papers use "command" only for a node of the tree. They use a narrower entry when the position in the tree is important.

## Related Work

- Parent: [Terms](../README.md) — the index of all entries.
- Child: [Root Command](./root-command/README.md) — the command at the top of the tree.
- Child: [Subcommand](./subcommand/README.md) — a command below a parent.
- Not a kind of command, but easy to confuse with one: [Action Handler](../action-handler/README.md).
- Feature papers that use the term:
  - [Command Model](../../features/command-model/README.md)
  - [Action Lifecycle](../../features/command-model/action-lifecycle/README.md)
  - [Command Declaration](../../features/command-model/command-declaration/README.md)
  - [Dispatch](../../features/command-model/dispatch/README.md)
  - [Error Handling](../../features/error-handling/README.md)
  - [Error Types](../../features/error-handling/error-types/README.md)
  - [Exit Control](../../features/error-handling/exit-control/README.md)
  - [Suggestions](../../features/error-handling/suggestions/README.md)
  - [Help Generation](../../features/help-generation/README.md)
  - [Help Content](../../features/help-generation/help-content/README.md)
  - [Help Display](../../features/help-generation/help-display/README.md)
  - [Help Layout](../../features/help-generation/help-layout/README.md)
  - [Option Parsing](../../features/option-parsing/README.md)
  - [Option Declaration](../../features/option-parsing/option-declaration/README.md)
  - [Parse Loop](../../features/option-parsing/parse-loop/README.md)
  - [Positional Rules](../../features/option-parsing/positional-rules/README.md)
  - [Value Sources](../../features/option-parsing/value-resolution/README.md)
  - [Option Checks](../../features/option-parsing/value-resolution/option-checks/README.md)
  - [Source Priority](../../features/option-parsing/value-resolution/source-priority/README.md)
  - [Positional Arguments](../../features/positional-arguments/README.md)

## Description

**One structure for every node.** All commands have the same parts:

- A name and, as an option, aliases.
- Options and positional arguments.
- Subcommands, which are commands too.
- An action handler, which is optional.
- Hooks and settings, for example the exit override and the help configuration.

**Two kinds of command.** A command is a root command or a subcommand. Its position in the tree makes the main difference. The table at the top of this entry compares the two kinds. Commander uses the same code for both kinds, thus a rule for one node applies at every level.

**A command is not the code that runs.** A command is a declaration. The [action handler](../action-handler/README.md) is the function that the command runs. Thus, a command can exist without an action handler. Such a command only sends control to its subcommands, or the program reads its values after the parse.

**Examples.** Think of the command line "git remote add origin". The root command represents "git". The words "remote" and "add" name subcommands, and "origin" is an [operand](../operand/README.md).

## Conclusion

A command is a node of the command tree. Its position makes it a root command or a subcommand, and its action handler is a separate thing.
