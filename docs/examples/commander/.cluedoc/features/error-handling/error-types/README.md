---
title: Error Types
sources:
  - lib/error.js
  - lib/command.js
---

```mermaid
flowchart TD
    F["an error object"] --> A["unknown option"]
    F --> B["unknown command"]
    F --> C["missing argument"]
    F --> D["missing option value"]
    F --> E["missing mandatory option"]
    F --> G["too many arguments"]
    F --> H["options in conflict"]
    F --> I["invalid value"]
    F --> J["error of the program"]
```

## Abstract

Commander knows the different kinds of mistake on a command line. Each kind has its own error code and a clear message. The invalid value error lets a [custom parser](../../../terms/custom-parser/README.md) reject a value. The program can also report its own errors through the same path. When two errors are possible, Commander reports the more useful one first.

## Introduction

A program that only prints text cannot tell a script what went wrong. Commander gives each error a code, thus a script or a test can examine the code and not the text. Each error also has an exit code, usually 1.

This paper lists the kinds of error, tells where each one starts, and describes the order of the checks. The exit path, which writes the message and exits, is a different step.

## Related Work

- Parent: [Error Handling](../README.md) — the parts of error handling and how they work together.
- The suggestion that an unknown option or command error can add: [Suggestions](../suggestions/README.md).
- The path that each error object goes to: [Exit Control](../exit-control/README.md).
- The scan that finds unknown options and missing option values: [Parse Loop](../../option-parsing/parse-loop/README.md).
- The count check of the [operands](../../../terms/operand/README.md): [Positional Arguments](../../positional-arguments/README.md).
- The checks after the parse: [Option Checks](../../option-parsing/value-resolution/option-checks/README.md).
- The custom parser that sends the invalid value error: [Value Processing](../../option-parsing/value-resolution/value-processing/README.md).

## Description

**Each kind of error has its own code.** The table shows each kind, where it starts, and what the message shows.

| Error | Where it starts | The message shows |
|---|---|---|
| Unknown option | The parse loop keeps an unknown word | The option, and a suggestion |
| Unknown command | No subcommand matches the first operand | The name, and a suggestion |
| Missing argument | A required argument slot has no word | The name of the argument |
| Missing option value | An option with a required value is the last word | The flags of the option |
| Missing mandatory option | The mandatory check | The flags of the option |
| Too many arguments | More operands than argument slots | The expected and the received count |
| Options in conflict | The conflict check | The two options or environment variables |
| Invalid value | A custom parser or a choice list | The option or argument, and the value |

**The invalid value error.** A custom parser or a choice list sends this error when it rejects a value. Commander catches the error and adds the option or the argument, and the value, to the message. Thus, the user sees a clear message and not an exception from deep in the code. The text of the error goes at the end of the message, and the error keeps its exit code. Commander does not catch other kinds of exception from a custom parser.

**Errors of the program.** The program can report its own errors through the same path. It gives a message and, as an option, an error code and an exit code. If it gives no codes, the exit code is 1 and the error code is a general error code.

**One error has priority over another.** Commander does not report an unknown option immediately. Some [commands](../../../terms/command/README.md) have [subcommands](../../../terms/command/subcommand/README.md) but no [action handler](../../../terms/action-handler/README.md). For such a command, Commander first examines the operands. If the first operand is not the name of a subcommand, the unknown command error has priority. Thus, the user sees the more useful message.

```mermaid
flowchart TD
    S["the command parsed its options"] --> Q1{"has subcommands,<br/>no action handler,<br/>and an operand?"}
    Q1 -- yes --> UC["unknown command error"]
    Q1 -- no --> Q2{"an unknown word<br/>was kept?"}
    Q2 -- yes --> UO["unknown option error"]
    Q2 -- no --> Q3["count check of the arguments"]
```

**Errors that an author can permit.** Two errors are on by default, and an author can turn them off for a command:

- *Unknown options.* When the author permits them, the unknown words join the operands.
- *Extra operands.* When the author permits them, Commander does not report "too many arguments". This check never applies when the last argument slot is variadic.

Subcommands that the parent makes get a copy of the extra operands setting.

**Errors of the author.** Some errors are mistakes of the author, not of the user. Examples are bad option flags, a duplicate command name, or an argument after a variadic slot. Commander reports these errors at declaration time as normal exceptions, without an error code. They do not go to the exit path.

## Conclusion

Each user mistake becomes an error object with its own code. A custom parser and the program itself use the same path. Commander reports the unknown command error before the unknown option error, because it is more useful. Next, read [Suggestions](../suggestions/README.md) to see how a message can name the correct word.
