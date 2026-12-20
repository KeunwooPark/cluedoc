---
title: Dispatch
sources:
  - lib/command.js
---

```mermaid
flowchart TD
    START["the program starts the parse<br/>on the root command"] --> PREP["restore the saved state"]
    PREP --> LEVEL["parse the options of this level"]
    LEVEL --> MATCH{"the first operand<br/>names a subcommand?"}
    MATCH -- yes --> DOWN["prepare the subcommand,<br/>run the pre-subcommand hooks"]
    DOWN --> LEVEL
    MATCH -- no --> STOP["this command runs or the parse ends"]
```

## Abstract

Dispatch is the walk from the [root command](../../../terms/command/root-command/README.md) to the [command](../../../terms/command/README.md) that runs. At each level, a command parses its options and examines the first [operand](../../../terms/operand/README.md). If the operand names a [subcommand](../../../terms/command/subcommand/README.md), control goes down one level. Aliases, a default command, and the help command change the match. Saved state makes each parse start from the same values.

## Introduction

The author declares a tree, but the user types a flat list of words. Dispatch connects the two. It reads the words one level at a time and selects one path down the tree. Only the last command on that path runs.

The reader must know two ideas. First, each level does the same steps, thus the walk is recursive. Second, a parse of the same program can occur more than one time, for example in tests. Each parse must start from the same values, not from the result of the previous parse.

## Related Work

- Parent: [Command Model](../README.md) — the parts of the command model and how they work together.
- The names and aliases that dispatch matches: [Command Declaration](../command-declaration/README.md).
- The scan that finds the operands at each level: [Parse Loop](../../option-parsing/parse-loop/README.md).
- What occurs after dispatch stops at an in-process command: [Action Lifecycle](../action-lifecycle/README.md).
- What occurs when the selected subcommand is a separate program: [External Subcommands](../external-subcommands/README.md).
- The message for an unknown command name: [Error Types](../../error-handling/error-types/README.md).

## Description

**The parse starts on the root command.** The program gives the root command a list of words, or it lets Commander read the words of the process. Commander knows the usual layouts of this list. For a normal Node.js script, it removes the runtime and the script path. For a packaged desktop application or for evaluated code, it removes only the first word. The author can also say that the list has only user words. If the root command has no name, Commander takes the name from the file name of the script.

**Saved state makes the parse repeatable.** Before the first parse, a command saves its option values and their value sources. Before each later parse, the command restores this saved state. It also clears the operands and the arguments of the previous parse. Dispatch does the same step on each subcommand before it sends control to it. A command that keeps option values as its own properties cannot restore them. Thus, Commander rejects a second parse of that command.

**Each level does the same steps.** When a command gets the words, it does these steps in order:

1. It parses the options that it knows. The other words become operands or unknown words.
2. It reads the environment variables and the implied values for its options.
3. It examines the first operand and selects the next step.

The diagram shows the order of the checks in step 3.

```mermaid
flowchart TD
    IN["the command parsed its options"] --> Q1{"first operand names a subcommand<br/>by name or alias?"}
    Q1 -- yes --> DISP["dispatch to that subcommand"]
    Q1 -- no --> Q2{"first operand is<br/>the help command?"}
    Q2 -- yes --> HELP["show help for the target"]
    Q2 -- no --> Q3{"a default command<br/>is set?"}
    Q3 -- yes --> DEFC["dispatch to the default command"]
    Q3 -- no --> Q4{"the command has an action handler?"}
    Q4 -- yes --> SELF["this command runs"]
    Q4 -- no --> Q5{"the command has subcommands?"}
    Q5 -- yes --> ERR["help or an unknown command error"]
    Q5 -- no --> END["the parse ends and the program reads the values"]
```

**Dispatch sends control down one level.** When the first operand names a subcommand, the parent does not keep that operand. It prepares the subcommand for a new parse. Then it runs its pre-subcommand [hooks](../../../terms/hook/README.md). The subcommand gets the other operands and the unknown words, and it parses them again in its own context. Thus, a subcommand can find its own options in words that the parent did not know.

**The help command and the default command.** Two special cases change the match:

- The *help command* is a built-in subcommand. Its default name is "help". If the user gives it with a subcommand name, Commander shows the help screen of that subcommand. Without a name, it shows the help screen of the parent.
- The *default command* gets control when no operand names a different subcommand. Before the default command gets the words, the parent checks for the help option. Thus, the help option shows the help screen of the parent.

**When no subcommand matches.** If the command has an [action handler](../../../terms/action-handler/README.md), the command runs. If it has no action handler but has subcommands, the user did not give a valid subcommand. With no operands, Commander shows the help screen as an error. With an operand, Commander reports an unknown command. If the command has neither, the parse ends, and the program reads the values.

## Conclusion

Dispatch is one set of steps that repeats at each level of the tree. Saved state makes each parse start clean. At each level, the first operand selects a subcommand, the help command, or the default command. If no subcommand matches, the current command runs, shows help, or reports an error. Next, read [Action Lifecycle](../action-lifecycle/README.md) to see what the selected command does.
