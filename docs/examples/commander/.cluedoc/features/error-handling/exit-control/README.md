---
title: Exit Control
sources:
  - lib/command.js
  - lib/error.js
---

```mermaid
flowchart LR
    MSG["error object with codes"] --> PRINT["write the message, and help if on"]
    PRINT --> OVR{"an exit override<br/>exists?"}
    OVR -- no --> KILL["stop the process with the exit code"]
    OVR -- yes --> HAND["give the error object to the program"]
    HAND --> CHOICE["the program decides what to do"]
```

## Abstract

Exit control is the last step of each error and of each normal exit. It writes the message through the output functions, and it can also write help. Then it stops the process with the exit code. A program can install an *exit override* to get the error object and keep the process alive. A program can also replace the output functions.

## Introduction

By default, a command line program writes its error and stops. This is correct for a user at a terminal. But it is not correct in all cases. A test must examine the error and then continue. A host program that contains the [command](../../../terms/command/README.md) tree must not stop when the user makes a mistake.

Thus, Commander sends every exit through one path, and the author can change that path. The path also handles normal exits, for example after the help screen or the version number.

## Related Work

- Parent: [Error Handling](../README.md) — the parts of error handling and how they work together.
- The error objects that come to this path: [Error Types](../error-types/README.md).
- The suggestion that is already in the message: [Suggestions](../suggestions/README.md).
- The help screen that this path can write: [Help Display](../../help-generation/help-display/README.md).
- The exit code of a child process, which also comes to the exit override: [External Subcommands](../../command-model/external-subcommands/README.md).

## Description

**The default exit path.** For an error, Commander does these steps:

1. It writes the message to the error stream.
2. If the author turned on help after errors, it also writes the help screen or a short line of text.
3. It stops the process with the exit code of the error.

**Normal exits use the same path.** The help screen and the version number also end with an exit through this path. These exits have their own codes. The table shows them.

| Exit | Exit code |
|---|---|
| The user asks for help | 0 |
| The user gives the version option | 0 |
| Help because a subcommand is missing | 1 |
| An error | The exit code of the error, usually 1 |

The version option is a built-in option that the author adds with the version text. It writes the version to standard output.

**The exit override.** A program can install an *exit override*. Then Commander gives each error object to the program and does not stop the process. The error object has the message, the error code, and the exit code. The program decides what to do. If the override returns and does not throw, Commander still stops the process. Thus, an override usually throws the error object again, or ends in a different way.

```mermaid
sequenceDiagram
    participant C as command
    participant O as exit override
    participant T as test or host program
    C->>C: write the message
    C->>O: the error object
    O-->>T: throw the error object
    T->>T: examine the codes and continue
```

If the author installs an exit override without a function, Commander uses a default override. The default override throws the error object. But it does not throw for the exit of an external [subcommand](../../../terms/command/subcommand/README.md), because that exit occurs later, outside the parse. Subcommands that the parent makes get a copy of the exit override.

**The output functions.** A program can replace the functions that write output. There are separate functions for these jobs:

- Write normal output, for example the help screen.
- Write error output.
- Change the text of an error message before Commander writes it, for example to add color.
- Give the width of each output and whether it supports color.

Thus, a test can catch all output in memory, and a host program can send it to a different place. Subcommands that the parent makes get a copy of the output functions.

**Help after errors.** By default, Commander writes only the message. An author can turn on help after errors. Then Commander writes a blank line and the help screen to the error stream after the message. The author can also give a short line of text. Then Commander writes that line in place of the full help screen.

## Conclusion

Exit control is one path for all exits. It writes the message, and help if on, then it stops the process or gives the error object to an exit override. Replaceable output functions and the exit override make Commander easy to test and to put inside other programs. To see the kinds of error that reach this path, read [Error Types](../error-types/README.md).
