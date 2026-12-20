---
title: Subcommand
aliases: [child command, nested command, sub-command]
sources:
  - lib/command.js
---

```mermaid
flowchart TD
    CMD["Command"] --> ROOT["Root Command"]
    CMD --> SUB["Subcommand"]
    SUB --> IN["in-process subcommand<br/>runs its action handler here"]
    SUB --> EXT["external subcommand<br/>a separate program"]
    SUB --> DEF["default command<br/>runs when no word names a subcommand"]
    SUB --> HELP["help command<br/>built in"]
```

## Abstract

A subcommand is a command that has a parent command, and the parse usually selects it by a word on the command line.

## Introduction

Larger tools group their work under verbs, and each verb is a subcommand. Many features change their behavior when a command has subcommands, thus several papers use the term. People also say "child command" or "nested command". The papers use "subcommand" for all of these.

## Related Work

- Parent: [Command](../README.md) — the comparison of a subcommand and the root command.
- Next to it: [Root Command](../root-command/README.md) — the command at the top of the tree.
- Feature papers that use the term:
  - [Command Model](../../../features/command-model/README.md)
  - [Action Lifecycle](../../../features/command-model/action-lifecycle/README.md)
  - [Command Declaration](../../../features/command-model/command-declaration/README.md)
  - [Dispatch](../../../features/command-model/dispatch/README.md)
  - [External Subcommands](../../../features/command-model/external-subcommands/README.md)
  - [Error Types](../../../features/error-handling/error-types/README.md)
  - [Exit Control](../../../features/error-handling/exit-control/README.md)
  - [Suggestions](../../../features/error-handling/suggestions/README.md)
  - [Help Generation](../../../features/help-generation/README.md)
  - [Help Content](../../../features/help-generation/help-content/README.md)
  - [Help Display](../../../features/help-generation/help-display/README.md)
  - [Help Layout](../../../features/help-generation/help-layout/README.md)
  - [Option Parsing](../../../features/option-parsing/README.md)
  - [Parse Loop](../../../features/option-parsing/parse-loop/README.md)
  - [Positional Rules](../../../features/option-parsing/positional-rules/README.md)
  - [Option Checks](../../../features/option-parsing/value-resolution/option-checks/README.md)
  - [Source Priority](../../../features/option-parsing/value-resolution/source-priority/README.md)
  - [Positional Arguments](../../../features/positional-arguments/README.md)

## Description

**Properties.**

- It has a name and can have aliases. Two subcommands of one parent cannot share a name or an alias.
- It is a full command. It can have its own options, arguments, subcommands, and action handler.
- If its parent makes it, it gets a copy of the settings of the parent.
- It parses the words that its parent did not use. Thus, it can find its own options among the unknown words of the parent.

**Special subcommands.** The table compares the subcommands that have special behavior.

| Subcommand | How it differs |
|---|---|
| In-process subcommand | It runs in the same program. This is the usual kind. |
| External subcommand | It is a separate program file. Commander starts it as a child process. |
| Default command | The parent sends control to it when no word names a subcommand. |
| Help command | By default, Commander adds it when a command has subcommands but no action handler. It shows the help of its parent, or of a subcommand that the user names. |

**Difference from an operand.** On the command line, the name of a subcommand looks like an operand. The parent compares its first operand with the names and aliases of its subcommands. If one matches, the word selects the subcommand and is not an operand any more.

## Conclusion

A subcommand is a full command with a parent. A word usually selects it, and it parses the words that its parent did not use.
