---
title: Shell Completion
sources:
  - completions.go
  - shell_completions.go
  - flag_groups.go
  - bash_completions.go
  - bash_completionsV2.go
  - zsh_completions.go
  - fish_completions.go
  - powershell_completions.go
  - active_help.go
---

```mermaid
flowchart LR
    subgraph STATIC ["Static part: installed one time"]
    S["completion script
    (bash, zsh, fish, PowerShell)"]
    end
    subgraph DYNAMIC ["Dynamic part: runs at each TAB"]
    E["completion engine
    in the program"]
    end
    U["user pushes TAB"] --> S
    S -->|"typed words"| E
    E -->|"candidates and a directive"| S
    S --> SHOW["the shell shows the candidates"]
```

## Abstract

With shell completion, the user pushes the tab key, and the shell completes the word. Cobra supplies this capability in two parts. A small *completion script* runs in the shell, and a *completion engine* runs in the program. The script sends the typed words to the program, and the engine finds the *candidates* with the command tree of the program. Thus, the candidates always agree with what the program can do.

## Introduction

Shell completion makes a command-line tool much easier to use. But in the old method, the author writes a large script by hand for each shell. This script copies the structure of the tool, and it becomes incorrect when the tool changes. Also, a static script cannot complete values that exist only at run time, for example the names of the jobs that run now.

Cobra puts the completion logic in the program itself. The script for each shell is small and does not know the tree. For each push of the tab key, it asks the program for candidates. The program walks the same tree that it uses to run commands. Thus, one engine serves all shells, and it stays correct when the tool changes.

## Related Work

- Parent: [Cobra](../../README.md) gives the overview of the framework.
- Child: [Completion Scripts](./completion-scripts/README.md) shows how the program writes a script for each shell.
- Child: [Completion Engine](./completion-engine/README.md) shows how the program answers each completion request.
- [Command Tree](../command-tree/README.md) shows the structure that the engine walks.
- [Command Lookup](../execution-and-dispatch/command-lookup/README.md) shows the walk that the engine also uses to find the command.
- [Flag Constraints](../flag-handling/flag-constraints/README.md) shows the required flags and flag groups that change the suggestions.
- [Argument Validation](../argument-validation/README.md) shows the list of permitted values, which also gives candidates.

## Description

Shell completion has a static part and a dynamic part. The static part is the completion script. The user installs it one time, and it does not change when the tool changes. The dynamic part is the completion engine. It runs each time the user pushes the tab key, and it reads the current tree and the current state of the system.

```mermaid
sequenceDiagram
    participant U as user
    participant S as completion script
    participant E as completion engine
    U->>S: app server st (TAB)
    S->>E: hidden completion request with "server" and "st"
    E->>E: find the command, select the candidates
    E-->>S: "start", "stop", then the directive
    S-->>U: show "start" and "stop"
```

**The main flow.** The two parts work together in a fixed order:

1. The user pushes the tab key after some words.
2. The completion script sends the words and the partial word to the program, as a hidden completion request.
3. The completion engine finds the command that the user completes, and selects the candidates.
4. The engine writes the candidates and a *directive*, which tells the shell how to use them.
5. The script reads this output and gives the candidates to the shell.

The script and the engine agree on a simple text protocol. Thus, the four shells need four small scripts, but only one engine.

**Completion scripts.** The program writes its own completion script for bash, zsh, fish, and PowerShell. The framework adds a completion command to the [root command](../../terms/root-command/README.md) for this purpose, and the author can hide or turn off this command. The framework also keeps an older bash generator that writes a large static script. [Completion Scripts](./completion-scripts/README.md) describes these scripts and the completion command.

**The completion engine.** The engine answers each request through a hidden command. It finds the [target command](../../terms/target-command/README.md), selects candidates, adds descriptions, and sets the directive. It can also add short messages for the user. [Completion Engine](./completion-engine/README.md) describes the engine and its three parts: candidate selection, directives, and active help.

```mermaid
flowchart TD
    SC["Shell Completion"] --> CS["Completion Scripts"]
    SC --> CE["Completion Engine"]
    CE --> SEL["Candidate Selection"]
    CE --> DIR["Completion Directives"]
    CE --> AH["Active Help"]
```

**What the engine uses from other features.** The engine does not have its own copy of the program structure. It uses the data of other features:

- the commands and their visibility, from the [Command Tree](../command-tree/README.md)
- the flags, the required flags, and the flag groups, from [Flag Handling](../flag-handling/README.md)
- the permitted values of positional arguments, from [Argument Validation](../argument-validation/README.md)
- the short descriptions, which [Help Text](../help-and-usage/help-text/README.md) also shows

## Conclusion

Shell completion splits the work between a small script in the shell and an engine in the program. The script is static and the user installs it one time. The engine runs at each push of the tab key and reads the real tree. To install completion for a shell, read [Completion Scripts](./completion-scripts/README.md). To see how the program selects candidates, read [Completion Engine](./completion-engine/README.md).
