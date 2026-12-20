---
title: Execution & Dispatch
sources:
  - command.go
  - args.go
  - cobra.go
  - completions.go
---

```mermaid
flowchart LR
    IN["words from the shell"] --> PREP["start at the root:
    add the built-in commands"]
    PREP --> LOOK["command lookup"]
    LOOK -->|"target found"| STEPS["target command:
    parse flags, check help"]
    LOOK -->|"unknown word"| SUG["command suggestions"]
    STEPS --> RUN["run sequence
    (lifecycle hooks)"]
    SUG --> ERR["error reporting"]
    RUN -->|"error"| ERR
```

## Abstract

Execution changes a flat list of typed words into a command that runs. It has four parts. Command lookup walks the command tree and selects the [target command](../../terms/target-command/README.md). Command suggestions help the user when a word matches no command. The lifecycle hooks run around the main action of the target command. Error reporting shows the user what went wrong. This paper shows how these parts work together, and each child paper describes one part.

## Introduction

The shell gives a program only a list of words. Some words name a path in the tree, and the other words are [flags](../../terms/flag/README.md), flag values, and positional arguments. The framework must find the correct command, give it the other words, and run it in a fixed order. If something goes wrong, the user must get a clear message.

Each of these tasks has its own rules. Thus, the framework keeps them in separate parts. The parts always operate in the same order, from the first word to the last message.

## Related Work

- Parent: [Cobra](../../README.md) gives the overview of the framework.
- Child: [Command Lookup](./command-lookup/README.md) shows how the dispatcher walks the tree and skips flags.
- Child: [Command Suggestions](./command-suggestions/README.md) shows how the framework suggests a near command name.
- Child: [Lifecycle Hooks](./lifecycle-hooks/README.md) shows the ordered hooks around the main action.
- Child: [Error Reporting](./error-reporting/README.md) shows how the framework shows errors and usage text.
- [Command Tree](../command-tree/README.md) shows the structure that the dispatcher walks.
- [Flag Parsing](../flag-handling/flag-parsing/README.md) shows how the target command parses its flags.
- [Argument Validation](../argument-validation/README.md) shows the check of the positional arguments.
- [Help Command and Flags](../help-and-usage/help-command-and-flags/README.md) shows the help and version items that the framework adds.

## Description

**The main flow.** One execution goes through five stages. The diagram shows the stages and the two paths that stop early.

```mermaid
flowchart TD
    A["1. start at the root command,
    add the built-in commands"] --> B["2. command lookup:
    find the target command"]
    B -->|"unknown word at the root"| E["5. error reporting"]
    B --> C["3. target command:
    parse flags, check help and version"]
    C -->|"help, version, or not runnable"| H["show help or version, stop"]
    C --> D["4. run sequence:
    checks, hooks, main action"]
    D -->|"error"| E
    D --> OK["done"]
```

**Start at the root.** Execution always starts at the [root command](../../terms/root-command/README.md), also when the author starts a different command. Before the walk, the framework adds the commands that it supplies:

1. It adds the help command, if the root command has subcommands.
2. It adds the hidden command for completion requests, but only when the shell calls it.
3. It adds the completion command. If the root command has no other subcommands, it adds this command only when the user calls it.

Then the framework makes sure that each command group that a child refers to exists. By default, the input words are the words of the process after the program name. The author can set different words, for example in a test.

**Command lookup.** The dispatcher walks the tree one command word at a time and skips flags and flag values. It stops at the deepest command that matches, and that command is the target command. The author can select one of two walk strategies. [Command Lookup](./command-lookup/README.md) describes the walk.

**Command suggestions.** If the first word matches no command at the root, the framework does not guess. It stops and shows the near command names. [Command Suggestions](./command-suggestions/README.md) describes when the framework makes suggestions and which names it selects.

**The steps of the target command.** When lookup finds the target command, the target command does these steps:

1. If the command is deprecated, it shows a warning.
2. It adds the help flag, and the version flag if the command has a version. Then it parses the other words.
3. If the user asks for help or for the version, it shows that text and stops.
4. If the command is not runnable, it shows its help and stops.
5. Otherwise, it starts the [run sequence](../../terms/run-sequence/README.md).

[Flag Parsing](../flag-handling/flag-parsing/README.md) describes step 2, and [Help Command and Flags](../help-and-usage/help-command-and-flags/README.md) describes steps 3 and 4.

**Lifecycle hooks.** The run sequence puts checks and optional hooks around the main action in a fixed order. If a check or a hook fails, the later steps do not occur. [Lifecycle Hooks](./lifecycle-hooks/README.md) describes the order.

**Error reporting.** All errors go back to the top of the execution. The framework then decides what to show: the help, the error message, the usage text, or a short hint. [Error Reporting](./error-reporting/README.md) describes these decisions and the settings that silence them.

## Conclusion

Execution is a fixed path: start at the root, look up the target command, prepare it, run its sequence, and report errors. Each stage has its own paper. To see how a line of words becomes a target command, read [Command Lookup](./command-lookup/README.md). To see what occurs when the command runs, read [Lifecycle Hooks](./lifecycle-hooks/README.md).
