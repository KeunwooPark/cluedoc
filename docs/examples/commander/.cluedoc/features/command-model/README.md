---
title: Command Model
sources:
  - lib/command.js
---

```mermaid
flowchart LR
    DECL["Command Declaration<br/>build the tree"] --> DISP["Dispatch<br/>walk the tree"]
    DISP --> Q{"kind of the<br/>selected command?"}
    Q -- "in-process" --> LIFE["Action Lifecycle<br/>hooks and the action handler"]
    Q -- "external" --> EXT["External Subcommands<br/>start a child process"]
```

## Abstract

The command model is the base of the framework. In this model, a program is a tree of named [commands](../../terms/command/README.md). The author builds the tree, and each parse walks the tree from the top to one command. Then that command runs. This paper names the four parts of the model and tells how they work together. Each part has its own paper.

## Introduction

A simple tool does only one thing, thus its command line has only options and [operands](../../terms/operand/README.md). Larger tools have verbs, for example "build", "serve", and "deploy". These verbs often have their own verbs. Without a structure, the code for these verbs becomes a large set of conditions. The command model gives them a structure: a tree with the [root command](../../terms/command/root-command/README.md) at the top.

The reader must know three ideas:

- The root command is a command. It is not a special case.
- All commands use the same structure. A [subcommand](../../terms/command/subcommand/README.md) is made in the same way as its parent, and it can have its own subcommands.
- One rule moves control down one level. Because the rule applies again at each level, the tree can have any depth.

## Related Work

- Parent: [Commander.js](../../README.md) — the full system and the place of the command tree in it.
- Child: [Command Declaration](./command-declaration/README.md) — how the author makes commands and attaches them to a parent.
- Child: [Dispatch](./dispatch/README.md) — how a parse goes from the root command down to the command that runs.
- Child: [External Subcommands](./external-subcommands/README.md) — how a subcommand runs as a separate program.
- Child: [Action Lifecycle](./action-lifecycle/README.md) — the [action handler](../../terms/action-handler/README.md) and the [hooks](../../terms/hook/README.md) of the command that runs.
- The parse loop, which separates options from operands at each level: [Option Parsing](../option-parsing/README.md).
- The operands that the selected command uses: [Positional Arguments](../positional-arguments/README.md).

## Description

The command model has two phases. In the first phase, the author declares the tree. In the second phase, each parse walks the tree and runs one command.

```mermaid
flowchart TD
    subgraph Declaration["declaration time"]
      D1["make a command"] --> D2["attach it to a parent"]
    end
    subgraph Parse["parse time"]
      P1["start at the root command"] --> P2["parse the options of this level"]
      P2 --> P3{"the first operand<br/>names a subcommand?"}
      P3 -- yes --> P4["go down one level"]
      P4 --> P2
      P3 -- no --> P5["this command runs"]
    end
    Declaration --> Parse
```

**Command Declaration.** The author makes each command with a name and, as an option, an argument signature. Then the author attaches it to a parent. A subcommand that the parent makes gets a copy of some settings from the parent. Commander does not let two subcommands of one parent use the same name or alias. See [Command Declaration](./command-declaration/README.md).

**Dispatch.** A parse starts at the root command. Each command parses the options that it knows. Then it examines the first operand. If the operand names a subcommand, the command sends control down one level. Aliases, a default command, and the help command change this match. Before each parse, a command restores its saved state, thus one parse does not change the next parse. See [Dispatch](./dispatch/README.md).

**External Subcommands.** A subcommand can be a separate program on disk, not code in the same process. Commander finds the file, starts it as a child process, and exits with its exit code. See [External Subcommands](./external-subcommands/README.md).

**Action Lifecycle.** When dispatch stops at a command with an action handler, Commander runs a fixed sequence of steps. The sequence is the pre-action hooks, the action handler, and the post-action hooks. The order stays the same when a step is asynchronous. See [Action Lifecycle](./action-lifecycle/README.md).

The table shows which part answers each question about a command.

| Question | Part |
|---|---|
| How does a command get into the tree? | Command Declaration |
| Which command runs for this command line? | Dispatch |
| What occurs if the command is a separate program? | External Subcommands |
| What occurs when an in-process command runs? | Action Lifecycle |

## Conclusion

The command model is a recursive tree. The author declares the tree, dispatch walks it, and one command runs, in this process or as a child process. Start with [Command Declaration](./command-declaration/README.md) to see how the tree gets its shape. Then read [Dispatch](./dispatch/README.md) to see how a command line selects one command.
