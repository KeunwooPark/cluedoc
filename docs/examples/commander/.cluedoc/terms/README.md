---
title: Terms
---

```mermaid
flowchart TD
    IDX["Terms"] --> CMD["Command"]
    CMD --> ROOT["Root Command"]
    CMD --> SUB["Subcommand"]
    IDX --> ACT["Action Handler"]
    IDX --> HOOK["Hook"]
    IDX --> OPD["Operand"]
    IDX --> CP["Custom Parser"]
```

## Abstract

This index lists the words that the Commander papers use with a special meaning. Each word has a short entry that defines it and compares it with the words that are easy to confuse with it.

## Introduction

Commander uses common command line words, but it gives some of them a narrow meaning. For example, "command" can mean the full program, one node of the command tree, or the code that runs. The papers use one word for one meaning only. The entries record these meanings, so every paper uses the same word for the same thing.

## Related Work

- Parent: [Commander.js](../README.md) — the overview of the framework and its feature tree.
- [Command](./command/README.md) — a node of the command tree, and the parent entry of the two kinds of command.
- [Action Handler](./action-handler/README.md) — the code of the author that a command runs.
- [Hook](./hook/README.md) — code of the author that runs at a fixed point around the action handler.
- [Operand](./operand/README.md) — a word of the command line that is not an option or an option value.
- [Custom Parser](./custom-parser/README.md) — a function that changes the raw text of an option or an argument into a value.

## Description

The list shows every entry, grouped by its top-level entry. Each entry has a one-line definition.

- [Command](./command/README.md) — a node of the command tree, with its own options, arguments, subcommands, and action handler.
  - [Root Command](./command/root-command/README.md) — the command at the top of the tree. It represents the full program.
  - [Subcommand](./command/subcommand/README.md) — a command that has a parent command. Usually a word on the command line selects it.
- [Action Handler](./action-handler/README.md) — the function that a command runs when the user selects it.
- [Hook](./hook/README.md) — a function that runs before a subcommand, before an action handler, or after an action handler.
- [Operand](./operand/README.md) — a word of the command line that is not an option or an option value.
- [Custom Parser](./custom-parser/README.md) — a function that changes the raw text of an option or an argument into a value.

Some words are not in this index, because one feature paper defines them fully. Examples are the value source and the positional argument. Their feature papers are [Value Sources](../features/option-parsing/value-resolution/README.md) and [Positional Arguments](../features/positional-arguments/README.md).

## Conclusion

Use these entries when a paper uses a word that you are not sure about. Start with [Command](./command/README.md), because the other entries refer to the command tree.
