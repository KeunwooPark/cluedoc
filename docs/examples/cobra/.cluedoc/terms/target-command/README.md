---
title: Target Command
sources:
  - command.go
  - completions.go
---

```mermaid
flowchart LR
    W["app server start --port 80"] --> D["dispatch"]
    D --> T["target command: start"]
    D --> A["words for it: --port 80"]
```

## Abstract

The target command is the command that dispatch selects to run for one line of words: the deepest command that the command words match.

## Introduction

A Cobra program has many commands, but one line of words runs only one of them. The papers call that command the target command. The term matters because most rules apply to the target command only: its flags, its argument rule, and its hooks.

## Related Work

- Parent: [Terms](../README.md) is the index of all terms.
- Feature papers that use this term:
  - [Command Tree](../../features/command-tree/README.md)
  - [Inherited Settings](../../features/command-tree/inherited-settings/README.md)
  - [Execution & Dispatch](../../features/execution-and-dispatch/README.md)
  - [Command Lookup](../../features/execution-and-dispatch/command-lookup/README.md)
  - [Error Reporting](../../features/execution-and-dispatch/error-reporting/README.md)
  - [Lifecycle Hooks](../../features/execution-and-dispatch/lifecycle-hooks/README.md)
  - [Flag Handling](../../features/flag-handling/README.md)
  - [Flag Constraints](../../features/flag-handling/flag-constraints/README.md)
  - [Flag Parsing](../../features/flag-handling/flag-parsing/README.md)
  - [Argument Validation](../../features/argument-validation/README.md)
  - [Help Text](../../features/help-and-usage/help-text/README.md)
  - [Shell Completion](../../features/shell-completion/README.md)
  - [Completion Engine](../../features/shell-completion/completion-engine/README.md)
  - [Completion Directives](../../features/shell-completion/completion-engine/completion-directives/README.md)

## Description

**What the target command gets.**

- All the words that remain after dispatch removes the command words.
- The merged set of its own flags and its inherited flags, which parses these words.
- The context of the root command, if it has no context of its own.

**What it does with them.** The target command parses its flags and checks its positional arguments. Then it starts its [run sequence](../run-sequence/README.md). If it is not runnable, it shows its help.

**Different from the [root command](../root-command/README.md).** The root command is always the same node, but the target command changes with each line of words. Some settings, for example the help template, come from the target command or from its nearest ancestor that sets them.

## Conclusion

The target command is the one command that runs for a line of words. Most checks and hooks apply to it, and not to the commands above it.
