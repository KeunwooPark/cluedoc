---
title: Command Lookup
sources:
  - command.go
---

```mermaid
sequenceDiagram
    participant U as user words
    participant D as dispatcher
    participant T as command tree
    U->>D: app server start --port 80
    D->>T: at root, the first command word is "server"
    T-->>D: child "server" matches
    D->>T: at server, the first command word is "start"
    T-->>D: child "start" matches
    D->>T: at start, no more command words
    T-->>D: target is "start", other words are "--port 80"
```

## Abstract

Command lookup is the walk that finds the [target command](../../../terms/target-command/README.md) for one line of words. The dispatcher starts at the [root command](../../../terms/root-command/README.md). At each level, it goes into the child whose name matches the next command word. When no child matches, the walk stops. The command where it stops is the target command, and the other words go to it.

## Introduction

The words from the shell mix command words with [flags](../../../terms/flag/README.md), flag values, and positional arguments. A simple search for the first word that is not a flag is not sufficient. Some flags take the next word as their value. If the dispatcher reads that value as a command word, it selects the wrong command or loses a positional argument.

Thus, the dispatcher examines flags and command words together, from the top of the tree to the bottom. It knows which flags take a value, and it skips these values.

## Related Work

- Parent: [Execution & Dispatch](../README.md) shows where lookup occurs in the full execution.
- [Command Suggestions](../command-suggestions/README.md) shows what occurs when the first word matches no command.
- [Command Names](../../command-tree/command-names/README.md) shows the names, aliases, and matching options that lookup compares.
- [Flag Parsing](../../flag-handling/flag-parsing/README.md) shows how the target command parses the words that lookup gives it.
- [Candidate Selection](../../shell-completion/completion-engine/candidate-selection/README.md) uses the same walk to find the command that the user completes.

## Description

**One step of the walk.** At each level, the dispatcher removes the flags and the flag values from the words that remain. Then it takes the first word that is left. If the name or an alias of a child matches that word, the dispatcher goes into that child. It removes only that one word from the list, and all other words stay in their order. If no child matches, the walk stops, and the current command is the target command. The program can also turn on case-insensitive matching and prefix matching of names.

**Flag values are not command words.** To find the next command word, the dispatcher skips each flag and each flag value. It uses the flags that the current command accepts. The rules are as follows:

- If a flag and its value are one word with an equals sign, the dispatcher skips only that word.
- If a flag needs a value and has no equals sign, the dispatcher also skips the next word.
- If a flag does not need a value, for example a true-or-false switch, the dispatcher does not skip the next word.
- If the dispatcher does not know a flag at the current level, it assumes that the flag needs a value.
- In the default strategy, a double dash stops the search. All words after it are positional arguments.

```mermaid
flowchart TD
    W["next word"] --> Q1{"Is it a flag?"}
    Q1 -->|"no"| CMD["command word: compare with the children"]
    Q1 -->|"yes"| Q2{"Has an equals sign,
    or takes no value?"}
    Q2 -->|"yes"| S1["skip this word only"]
    Q2 -->|"no, or unknown flag"| S2["skip this word and the next word"]
```

The last rule about unknown flags has an effect. Assume that a flag belongs to a child, and the user types it before the name of the child. At the parent level, the dispatcher does not know the flag. Thus, it skips the next word as a value.

**Two walk strategies.** The default strategy finds the target command first. Then the target command parses all the flags. The other strategy is *traverse children*, and the author turns it on at the root command. With this strategy, the dispatcher parses the flags of each level before it goes down to the next level. Thus, a parent can accept its own [local flag](../../../terms/flag/local-flag/README.md) before the name of a child.

```mermaid
flowchart TD
    W["input words"] --> Q{"Is traverse children on?"}
    Q -->|"no (default)"| F1["find the target command"]
    F1 --> F2["the target command parses all flags"]
    Q -->|"yes"| T1["collect the flags of this level"]
    T1 --> T2{"Does a child match the next word?"}
    T2 -->|"yes"| T3["parse the flags of this level,
    go into that child"]
    T3 --> T1
    T2 -->|"no"| R
    F2 --> R["target command and the words that remain"]
```

Both strategies give a target command and the words that remain. But they are different in two failure cases:

- With traverse children, if a parent cannot parse its flags, lookup fails with that error.
- The default strategy applies a default argument check to a target command without an argument rule. At the root command, this check rejects an unknown command word. Traverse children does not apply this check.

## Conclusion

Command lookup goes down the tree while a child name matches the next command word. It skips flags and flag values, and it assumes that an unknown flag takes a value. The default strategy leaves all flags to the target command. Traverse children lets each parent parse its own flags on the way down. To see what occurs when no child matches at the root, read [Command Suggestions](../command-suggestions/README.md).
