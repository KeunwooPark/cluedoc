---
title: External Subcommands
sources:
  - lib/command.js
---

```mermaid
flowchart LR
    D["dispatch selects<br/>an external subcommand"] --> CHK["check mandatory options<br/>and conflicts"]
    CHK --> FIND["find the program file"]
    FIND --> RUN["start a child process"]
    RUN --> SIG["send signals, share input and output"]
    SIG --> EXIT["exit with the code of the child process"]
```

## Abstract

An external subcommand is a [subcommand](../../../terms/command/subcommand/README.md) that is a separate program on disk. When dispatch selects it, Commander finds the program file and starts it as a child process. The child process gets the other words of the command line. When it stops, the parent program exits with the same exit code. Thus, one program can be a family of separate programs.

## Introduction

Some tools are large, and each verb is almost a separate tool. For example, a version control tool can have a separate program for each verb. Each program has its own options and its own code. The [root command](../../../terms/command/root-command/README.md) only needs to know the names of the verbs and where their programs are.

An external subcommand has no [action handler](../../../terms/action-handler/README.md). The author declares it with a description in the same step as its name. The parent does not parse the options of the child program. It sends the words to the child program as they are.

## Related Work

- Parent: [Command Model](../README.md) — the parts of the command model and how they work together.
- The declaration that makes a subcommand external: [Command Declaration](../command-declaration/README.md).
- The walk that selects the subcommand: [Dispatch](../dispatch/README.md).
- The checks that run before the child process starts: [Option Checks](../../option-parsing/value-resolution/option-checks/README.md).
- The exit override that gets the exit code of the child process: [Exit Control](../../error-handling/exit-control/README.md).
- The in-process alternative: [Action Lifecycle](../action-lifecycle/README.md).

## Description

**Checks before the start.** The parent first checks the mandatory options and the conflict rules of the active branch. Commander does not check for the help option first, because the child program can have its own help option. If a check fails, the child process does not start.

**The name of the program file.** By default, the file name is the name of the parent, a hyphen, and the name of the subcommand. For example, the subcommand "install" of the program "pm" uses the file "pm-install". The author can give a different file name in the declaration.

**The search for the file.** Commander looks for a local file first, and then for a program on the system path. The search uses the steps that follow:

1. Commander finds the folder of the main script. It follows symbolic links to find the real folder. The author can set a different folder, relative to that folder.
2. Commander looks for the file name in this folder.
3. If the file name has no script extension, Commander also tries the usual extensions for JavaScript and TypeScript.
4. If no file has the expected name, Commander also tries the name of the main script, a hyphen, and the name of the subcommand. It does not do this step when the author gave a file name.
5. If no local file exists, Commander uses the name as a program on the system path.

```mermaid
flowchart TD
    S1["the folder of the real main script"] --> S2{"file with the<br/>expected name?"}
    S2 -- yes --> FOUND["use this file"]
    S2 -- no --> S3{"file with a script<br/>extension added?"}
    S3 -- yes --> FOUND
    S3 -- no --> S4{"file with the<br/>script name as prefix?"}
    S4 -- yes --> FOUND
    S4 -- no --> PATH["use the name as a program<br/>on the system path"]
```

**How the child process starts.** If the file is a script, Commander starts it with the same Node.js runtime as the parent. If the parent runs with the debugger, the child process gets the next debug port. Thus, the two processes do not use the same port. On Windows, Commander always starts the file with Node.js, and the file must exist.

**Signals, streams, and the exit code.** The child process uses the same input and output streams as the parent. Commander sends the usual stop signals and user signals to the child process. When the child process stops, the parent exits with the same exit code. If a signal stopped the child process, the exit code is 1.

```mermaid
sequenceDiagram
    participant P as parent program
    participant C as child process
    P->>C: start with the other words
    Note over P,C: shared input and output streams
    P-->>C: send a stop signal or a user signal
    C-->>P: the process closes with a code
    P->>P: exit with that code, or give it to the exit override
```

**Failure cases.** These cases stop the parent:

- The file does not exist. Commander reports an error that tells where it searched. The error also tells how to declare an in-process subcommand or a different file name.
- The file exists, but the system does not let Commander run it. Commander reports that the file is not executable.
- The child process cannot start for a different reason. The parent exits with the code 1.

If an exit override exists, Commander gives the exit code to the override and does not exit.

## Conclusion

An external subcommand is a child process that the parent finds by name. The parent checks the options of the active branch, finds the file, and starts it. Then it shares its streams and signals with the child and exits with the child's exit code. To compare with a subcommand that runs in the same process, read [Action Lifecycle](../action-lifecycle/README.md).
