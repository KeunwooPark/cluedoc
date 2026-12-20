---
title: Action Handler
aliases: [action, action callback]
sources:
  - lib/command.js
---

| | Command | Action Handler | Hook |
|---|---|---|---|
| What it is | A node of the command tree | A function of the author | A function of the author |
| How many | Many in a tree | One for each command, at most | Many for each command |
| When it runs | It does not run. It is a declaration. | When the user selects its command | Around a subcommand or an action handler |
| What it gets | Not applicable | The arguments, the option values, and the command | Two commands |

## Abstract

An action handler is the function of the author that a command runs when the parse selects that command.

## Introduction

The action handler is where the real work of a program occurs. Commander's own guides often call it "the action". Thus, readers confuse it with the command itself, and with a hook. The papers use "action handler" for the function, and "command" for the node of the tree.

## Related Work

- Parent: [Terms](../README.md) — the index of all entries.
- Easy to confuse with: [Command](../command/README.md) and [Hook](../hook/README.md).
- Feature papers that use the term:
  - [Command Model](../../features/command-model/README.md)
  - [Action Lifecycle](../../features/command-model/action-lifecycle/README.md)
  - [Dispatch](../../features/command-model/dispatch/README.md)
  - [External Subcommands](../../features/command-model/external-subcommands/README.md)
  - [Error Types](../../features/error-handling/error-types/README.md)
  - [Help Content](../../features/help-generation/help-content/README.md)
  - [Help Display](../../features/help-generation/help-display/README.md)
  - [Value Sources](../../features/option-parsing/value-resolution/README.md)
  - [Option Checks](../../features/option-parsing/value-resolution/option-checks/README.md)
  - [Positional Arguments](../../features/positional-arguments/README.md)

## Description

**Properties.**

- A command has one action handler at most. If the author sets a second one, it replaces the first.
- It gets one value for each declared argument, then the option values, then the command.
- It can return a promise. Then the program must use the asynchronous parse.

**The action handler changes the dispatch.** Commander runs the action handler of a command when no subcommand matches and no default command is set. If a command has subcommands but no action handler, Commander shows help or reports an unknown command. Such a command also gets the built-in help command.

**Difference from a hook.** A hook does not do the main task. It runs before or after the action handler, often on an ancestor command. A hook gets the command that has the hook and the command that runs, but it does not get the arguments.

## Conclusion

The command is the node, and the action handler is the code that the node runs.
