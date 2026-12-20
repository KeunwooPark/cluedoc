---
title: Help Display
sources:
  - lib/command.js
---

```mermaid
flowchart TD
    T1["help option or help command"] --> SHOW1["standard output, exit with 0"]
    T2["subcommand necessary<br/>but not given"] --> SHOW2["standard error, exit with 1"]
    T3["an error with<br/>help after errors on"] --> SHOW3["standard error, exit with the error code"]
```

## Abstract

Help display decides when the help screen appears, where it goes, and how the program exits after it. Three triggers show the help screen: a request from the user, a missing [subcommand](../../../terms/command/subcommand/README.md), and an error. Each trigger has its own output stream and exit code. The author can add text before and after the screen, and can change the help option and the help command.

## Introduction

A help screen is useful in two situations. The user can ask for it. Or the program can show it when the user did not give enough to run. In the first situation, help is the normal result. In the second situation, help is an error, and scripts must see a failure.

Thus, the same screen needs different streams and exit codes. This paper describes the triggers, the extra text, and the settings of the built-in help option and help command.

## Related Work

- Parent: [Help Generation](../README.md) — the parts of help generation and how they work together.
- The content of the screen: [Help Content](../help-content/README.md).
- The arrangement of the screen: [Help Layout](../help-layout/README.md).
- The walk that finds the help command and the missing subcommand: [Dispatch](../../command-model/dispatch/README.md).
- The exit path and the help after errors setting: [Exit Control](../../error-handling/exit-control/README.md).

## Description

**Three triggers.** The table shows when the help screen appears and how the program exits.

| Trigger | Output stream | Exit code |
|---|---|---|
| The user gives the help option or the help command | Standard output | 0 |
| A command with subcommands gets no subcommand and has no [action handler](../../../terms/action-handler/README.md) | Standard error | 1 |
| An error occurs and the author turned on help after errors | Standard error | The exit code of the error |

For the second trigger, if the program already set a nonzero exit code, Commander uses that code. All three triggers exit through the same exit path as errors. Thus, an exit override also gets the help exits.

**The help option.** Each [command](../../../terms/command/README.md) has a built-in help option with a short flag and a long flag. Commander looks for it after the command parses its options, and before the option checks. Thus, the help option works also when a mandatory option has no value. The author can change the flags and the description of the help option, or turn it off.

**The help command.** The help command is a built-in subcommand. With a subcommand name, it shows the help screen of that subcommand. Without a name, it shows the help screen of its parent. For an external subcommand, Commander starts the child program with the help option. The author can change the name, the arguments, and the description of the help command, or turn it on or off.

```mermaid
flowchart LR
    HC["help command"] --> Q{"a subcommand name given?"}
    Q -- no --> P["help of the parent"]
    Q -- yes --> K{"external subcommand?"}
    K -- no --> S["help of that subcommand"]
    K -- yes --> X["start the child program<br/>with the help option"]
```

**Extra text.** An author can add text in four positions around the screen. The text can be fixed, or a function can make it when the screen appears.

| Position | Where it shows |
|---|---|
| Before all | Before the screen of this command and of each command below it |
| Before | Before the screen of this command only |
| After | After the screen of this command only |
| After all | After the screen of this command and of each command below it |

The "before all" text runs from the root command down, and the "after all" text runs from the command up. Thus, the text of the [root command](../../../terms/command/root-command/README.md) is the outer frame.

**Short text in place of help.** For errors, the author can give a short line of text in place of the full help screen. For example, the line can tell the user to add the help option. Commander writes this line after the error message.

## Conclusion

Help display connects the help screen to the exit path. A request from the user goes to standard output with code 0. A missing subcommand or an error goes to standard error with a failure code. Extra text frames the screen, and an author can change the built-in help option and help command. To see the full exit path, read [Exit Control](../../error-handling/exit-control/README.md).
