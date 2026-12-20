---
title: Root Command
aliases: [top-level command]
sources:
  - lib/command.js
---

```mermaid
flowchart TD
    CMD["Command"] --> ROOT["Root Command<br/>the top of the tree"]
    CMD --> SUB["Subcommand<br/>a node below a parent"]
    ROOT --> SUB
```

## Abstract

The root command is the command at the top of the command tree, and it represents the full program.

## Introduction

Each parse starts at the root command, thus the overview of the framework depends on it. Commander's own guides call the root command "the program". The papers use "program" only for the full software that the author writes, and "root command" for the node.

## Related Work

- Parent: [Command](../README.md) — the comparison of the root command and a subcommand.
- Next to it: [Subcommand](../subcommand/README.md) — the kind of command below the root command.
- Feature papers that use the term:
  - [Command Model](../../../features/command-model/README.md)
  - [Action Lifecycle](../../../features/command-model/action-lifecycle/README.md)
  - [Command Declaration](../../../features/command-model/command-declaration/README.md)
  - [Dispatch](../../../features/command-model/dispatch/README.md)
  - [External Subcommands](../../../features/command-model/external-subcommands/README.md)
  - [Help Display](../../../features/help-generation/help-display/README.md)
  - [Option Checks](../../../features/option-parsing/value-resolution/option-checks/README.md)

## Description

**Properties.**

- It has no parent command.
- If the author does not give it a name, it takes the file name of the main script. If no script is known, its name is "program".
- It receives the words of the command line first. It decides where the words of the user start in the list from the operating system.
- Its settings go to each subcommand that it makes, thus a setting on the root command applies to the full tree.
- Its pre-action and post-action hooks also run for every command below it.

**Difference from a subcommand.** A subcommand has a parent, and a word on the command line usually selects it. The root command has no parent, and the parse always starts at it. A small tool can have only a root command, with no subcommands.

## Conclusion

The root command is the top of the command tree, and every parse starts at it.
