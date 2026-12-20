---
title: Commander.js
repo: tj/commander.js
sources:
  - lib/command.js
  - lib/option.js
  - lib/argument.js
  - lib/help.js
  - lib/error.js
  - lib/suggestSimilar.js
---

```mermaid
flowchart TD
    RAW["words from the command line"] --> CM["Command Model<br/>walk the command tree"]
    CM -- "at each level" --> OP["Option Parsing<br/>options and their values"]
    OP -- "operands" --> CM
    CM -- "the selected command" --> ARGS["Positional Arguments<br/>the operands in their slots"]
    ARGS --> DONE(["the action handler runs"])
    OP -. "a mistake" .-> ERR["Error Handling<br/>messages and exit"]
    ARGS -. "a mistake" .-> ERR
    CM -. "the declarations" .-> HELP["Help Generation<br/>the help screen"]
```

## Abstract

Commander is a framework for command line programs in Node.js. An author declares the [commands](./terms/command/README.md), options, and arguments of a program. Then Commander reads the words that the user types and gives the program the correct values. It also runs the correct code for the command that the user selects. This root paper divides the framework into a small set of capabilities. Each capability has its own paper.

## Introduction

All command line programs must do the same work with their input. The operating system gives the program only a flat list of words. The program must find the options and their values in this list. It must change text into useful types, find mistakes, and run the correct code. This work is difficult to do correctly by hand, especially when a program has [subcommands](./terms/command/subcommand/README.md) and a help screen.

Commander lets the author declare this structure instead. The author tells Commander what the program accepts, and Commander does the parse. The reader needs one model to start. A program is a tree of commands, and a parse is a walk down this tree. Each command takes the options that it knows and sends the other words to a subcommand. At the end, one command runs.

## Related Work

This set of papers divides the framework by capability. Each top-level feature is an overview, and its child papers hold the detail. Start here, then go down the tree:

- [Command Model](./features/command-model/README.md) — how the author builds the command tree, and how a parse walks it to the command that runs.
- [Option Parsing](./features/option-parsing/README.md) — how Commander finds options on the command line and sets their final values.
- [Positional Arguments](./features/positional-arguments/README.md) — the [operands](./terms/operand/README.md) that a command uses, in their order.
- [Help Generation](./features/help-generation/README.md) — the help screen that Commander makes from the declarations.
- [Error Handling](./features/error-handling/README.md) — error messages, suggestions, and control of the exit.

The words that these papers use with a special meaning have their own entries:

- [Terms](./terms/README.md) — the vocabulary of the framework, for example the difference between a command, a subcommand, and an action handler.

## Description

The framework has one main idea and a set of capabilities around it.

**The main idea is the command tree.** The program itself is the [root command](./terms/command/root-command/README.md). Each command can have subcommands, and each subcommand can have its own subcommands. Commander walks this tree from the root command for each parse. Each command takes the options that it knows. If the next operand is the name of a subcommand, control goes down one level.

```mermaid
flowchart LR
    P["root command"] --> A["build"]
    P --> B["serve"]
    P --> C["deploy"]
    C --> C1["staging"]
    C --> C2["prod"]
    P -. "help and version options" .-> P
```

**The capabilities are around this idea.** Five top-level features do the work. The diagram shows the order in which they act on one command line.

```mermaid
sequenceDiagram
    participant U as user
    participant CM as Command Model
    participant OP as Option Parsing
    participant PA as Positional Arguments
    participant EH as Error Handling
    U->>CM: the words of the command line
    loop each level of the tree
        CM->>OP: parse the words of this level
        OP-->>CM: option values, operands, unknown words
    end
    CM->>PA: fill the slots of the selected command
    PA-->>CM: the arguments
    CM->>CM: run the action handler
    OP--)EH: a mistake
    EH-->>U: a message and an exit code
```

The table gives the function of each top-level feature and the parts that its child papers describe.

| Feature | Function | Parts |
|---|---|---|
| Command Model | It builds the command tree and selects the command that runs. | Declaration, dispatch, external subcommands, the action lifecycle |
| Option Parsing | It finds the options and sets their final values. | Declaration, the parse loop, positional rules, value sources |
| Positional Arguments | It puts the operands into the declared argument slots. | One paper |
| Help Generation | It makes the help screen from the declarations. | Content, layout, display |
| Error Handling | It changes each failure into a clear message with an exit code. | Error types, suggestions, exit control |

Options and arguments share one tool. A [custom parser](./terms/custom-parser/README.md) changes the raw text of an option or an argument into a different value. Each top-level paper is an overview. Go down to its child papers for the rules and the failure cases.

## Conclusion

Commander is a declared command tree plus a set of runtime capabilities. These capabilities examine each real command line against the tree. Read the [Command Model](./features/command-model/README.md) next, because all other capabilities walk the tree that it makes. Then read [Option Parsing](./features/option-parsing/README.md), which describes the parse loop. The parse loop does most of the work. If a word in these papers is not clear, look for it in the [Terms](./terms/README.md).
