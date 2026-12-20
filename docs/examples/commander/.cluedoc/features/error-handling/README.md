---
title: Error Handling
sources:
  - lib/error.js
  - lib/suggestSimilar.js
  - lib/command.js
---

```mermaid
flowchart LR
    BAD["a mistake on<br/>the command line"] --> TYPES["Error Types<br/>a message and two codes"]
    TYPES --> SUG["Suggestions<br/>a possible correct name"]
    SUG --> EXIT["Exit Control<br/>write, then exit or give back"]
```

## Abstract

Error handling is how Commander rejects an incorrect command line. Commander makes an error object with a clear message, an error code, and an exit code. For a word with a spelling mistake, it often adds a suggestion. Then the exit path writes the message and stops the process, or it gives the error object to the program. This paper names these three parts and tells how they work together.

## Introduction

Users make mistakes. They forget a necessary value, give an unknown option, or use the name of a [command](../../terms/command/README.md) that does not exist. A tool must not answer these mistakes with a stack trace or with incorrect behavior. Good error handling changes each mistake into a short message. If possible, it also tells the user what they possibly meant.

The reader must know two ideas. First, each error is an *error object* with an error code and an exit code. Thus, scripts and tests can examine the error, and they do not have to read the text. Second, an author can change the exit path. This makes the framework easy to test and easy to put inside other programs.

## Related Work

- Parent: [Commander.js](../../README.md) — error handling as a support capability for the full system.
- Child: [Error Types](./error-types/README.md) — each type of error, its code, and which error has priority.
- Child: [Suggestions](./suggestions/README.md) — how Commander finds a possible correct name for a spelling mistake.
- Child: [Exit Control](./exit-control/README.md) — how the message is written and how the program exits.
- The source of unknown option errors: [Parse Loop](../option-parsing/parse-loop/README.md).
- The source of unknown command errors: [Dispatch](../command-model/dispatch/README.md).
- The sources of mandatory and conflict errors: [Option Checks](../option-parsing/value-resolution/option-checks/README.md).
- The help screen that an error can show: [Help Display](../help-generation/help-display/README.md).

## Description

Each failure goes through the three parts in order. The capabilities that find mistakes do not write messages or exit. They make an error object and give it to the exit path.

```mermaid
sequenceDiagram
    participant F as capability that finds the mistake
    participant S as suggestions
    participant X as exit path
    participant P as program
    F->>S: unknown option or unknown command?
    S-->>F: a possible correct name, or nothing
    F->>X: message, error code, exit code
    X->>X: write the message, and help if on
    alt no exit override
        X->>X: stop the process with the exit code
    else exit override
        X->>P: the error object
    end
```

**Error Types.** Each kind of mistake has its own error code, for example unknown option, missing argument, or invalid value. A [custom parser](../../terms/custom-parser/README.md) can also reject a value, and the program can report its own errors. When two errors are possible, Commander reports the more useful one. See [Error Types](./error-types/README.md).

**Suggestions.** If an unknown option or command is near a known name, Commander adds the known name to the message. It measures the edit distance between the two words and keeps only close matches. An author can turn suggestions off. See [Suggestions](./suggestions/README.md).

**Exit Control.** The exit path writes the message to the error stream. It can also write the help screen. Then it stops the process, or it gives the error object to an exit override. Help and version exits use the same path. See [Exit Control](./exit-control/README.md).

The table shows the settings of each part.

| Setting | Part | Default |
|---|---|---|
| Permit unknown options | Error Types | Off |
| Permit extra [operands](../../terms/operand/README.md) | Error Types | Off |
| Suggestions | Suggestions | On |
| Help after errors | Exit Control | Off |
| Exit override | Exit Control | None |
| Output functions | Exit Control | Standard output and standard error |

## Conclusion

Error handling is three steps: classify the mistake, suggest a correction, and exit or give the error back. Each error object has an error code and an exit code, thus programs and tests can examine it. Start with [Error Types](./error-types/README.md) to see the kinds of mistake. Then read [Exit Control](./exit-control/README.md) to see how a program can take control of the exit.
