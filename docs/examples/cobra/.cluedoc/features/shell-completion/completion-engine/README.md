---
title: Completion Engine
sources:
  - completions.go
  - active_help.go
  - flag_groups.go
  - shell_completions.go
---

```mermaid
flowchart LR
    REQ["hidden completion request:
    typed words + partial word"] --> FIND["find the target command"]
    FIND --> SEL["select candidates"]
    SEL --> DESC["add or remove descriptions"]
    DESC --> DIR["set the directive"]
    DIR --> OUT["write candidates,
    then the directive"]
    AH["active help messages"] -.-> OUT
```

## Abstract

The completion engine is the part of shell completion that runs in the program. It answers each request from a completion script through a hidden command. The engine finds the command that the user completes, selects the candidates, and returns them with a directive for the shell. It can also return short messages that help the user. One engine serves the scripts of all four shells.

## Introduction

A completion script knows nothing about the tool. It sends the words that the user typed and asks for candidates. Thus, the program must answer a new type of question: not "what must I do?", but "what can the user type next?".

The engine answers this question with the same data that the program uses to run. It walks the same tree, parses the same flags, and reads the same rules. Thus, the candidates agree with what the program accepts. The engine also lets the author add candidates that the program calculates at run time.

## Related Work

- Parent: [Shell Completion](../README.md) shows how the engine and the scripts work together.
- Child: [Candidate Selection](./candidate-selection/README.md) shows which candidates the engine selects for each type of word.
- Child: [Completion Directives](./completion-directives/README.md) shows the instructions that the engine gives to the shell.
- Child: [Active Help](./active-help/README.md) shows the messages that the engine adds for the user.
- [Completion Scripts](../completion-scripts/README.md) shows the scripts that send the requests.
- [Command Lookup](../../execution-and-dispatch/command-lookup/README.md) shows the walk that the engine uses to find the command.

## Description

**The hidden request command.** The engine answers requests through a hidden command, which the framework adds to the [root command](../../../terms/root-command/README.md). The framework adds this command only when the shell calls it, so it does not change the tree in a normal run. The command has two names:

- The first name gives candidates with descriptions.
- The second name gives candidates without descriptions.

The command does not parse flags itself. It gets the typed words, and the last word is the partial word that the user completes. The partial word can be empty.

**The output protocol.** The command writes its answer to the output stream in a fixed form:

```
start	Start the server       <- one candidate on each line,
stop	Stop the server           with an optional description after a tab
:4                             <- last line: a colon and the directive as a number
```

The engine keeps only the first line of each candidate, and it removes spaces at the start and the end. Debug messages and errors go to the error stream, and the script ignores them. The user can also name a debug file with an environment variable. If the engine finds an error, it still writes the directive. Thus, the script always gets a complete answer.

**The flow of one request.** The engine handles each request in the same order:

1. It finds the [target command](../../../terms/target-command/README.md) with the same walk as dispatch. If it cannot find a command, it returns no candidates.
2. It parses the flags that the user typed, and finds which type of word the user completes.
3. It selects the candidates for that type of word.
4. It keeps or removes the descriptions.
5. It sets the directive, and removes active help messages if the user turned them off.
6. It writes the output.

```mermaid
sequenceDiagram
    participant S as script
    participant H as hidden request command
    participant T as command tree
    S->>H: server start --port (TAB)
    H->>T: walk the tree
    T-->>H: target command is "start"
    H->>H: the user completes a flag value
    H->>H: call the completion function of the flag
    H-->>S: "80", "8080", ":4"
```

**Descriptions.** A candidate can carry a description after a tab character. The engine removes all descriptions in two cases. The first case is a request through the second name of the command. The second case is when the user turns off descriptions with an environment variable. This variable has one form for each program and one form for all programs.

**Candidate selection.** The engine first finds which type of word the user completes: a flag value, a flag name, or another word. Each type has its own rules, and the author can add completion functions. [Candidate Selection](./candidate-selection/README.md) describes these rules.

**Directives.** With the candidates, the engine returns a directive. The directive tells the shell, for example, not to add a space or not to complete file names. [Completion Directives](./completion-directives/README.md) describes each directive and the default directive of a command.

**Active help.** A completion function can add short messages for the user, which the shell shows below the candidates. The user can turn these messages off. [Active Help](./active-help/README.md) describes these messages.

## Conclusion

The completion engine is a hidden command that answers one question: what can the user type next? It finds the target command, selects candidates, and writes them in a simple protocol that ends with a directive. To see the rules for each type of word, read [Candidate Selection](./candidate-selection/README.md). To see how the shell uses the answer, read [Completion Directives](./completion-directives/README.md).
