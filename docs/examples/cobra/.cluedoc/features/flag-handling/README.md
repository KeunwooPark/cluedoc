---
title: Flag Handling
sources:
  - command.go
  - flag_groups.go
  - shell_completions.go
---

```mermaid
flowchart LR
    TREE["command tree
    (flags declared on each command)"] --> SCOPE["Flag Scopes:
    which flags a command accepts"]
    SCOPE --> PARSE["Flag Parsing:
    words become flag values
    and positional arguments"]
    PARSE --> CONS["Flag Constraints:
    required flags and flag groups"]
    CONS --> RUN["main action"]
```

## Abstract

A [flag](../../terms/flag/README.md) is a named option that the user sets on a command. Flag Handling is the part of Cobra that decides which flags a command accepts, reads their values from the typed words, and checks the rules about them. It has three parts: flag scopes, flag parsing, and flag constraints. This paper shows how the three parts work together. Each part has its own child paper with its rules.

## Introduction

Flags have two natural scopes. Some flags are for one action only, for example the name of an output file. Other flags are for all actions, for example a switch for more output. A framework must support both scopes, or the author must declare the same flag again on each command.

A framework must also do two more tasks. It must separate the flags from the positional arguments in the typed words. And it must check the rules that real programs have, for example "this flag is necessary" or "these two flags cannot occur together". Cobra does these three tasks for the author. The author only declares the flags and the rules.

## Related Work

- Parent: [Cobra](../../README.md) gives the overview of the framework.
- Child: [Flag Scopes](./flag-scopes/README.md) shows how a command gets its set of flags from its own declarations and from its ancestors.
- Child: [Flag Parsing](./flag-parsing/README.md) shows how the parser reads the words and what options change the parse.
- Child: [Flag Constraints](./flag-constraints/README.md) shows the checks of required flags and flag groups.
- [Command Tree](../command-tree/README.md) shows the structure that carries the flags from parent to child.
- [Execution & Dispatch](../execution-and-dispatch/README.md) shows how the dispatcher skips flags while it finds the target command.
- [Lifecycle Hooks](../execution-and-dispatch/lifecycle-hooks/README.md) shows where the flag checks occur in the run sequence.
- [Argument Validation](../argument-validation/README.md) shows the rules for the positional arguments that remain after the parse.
- [Help Text](../help-and-usage/help-text/README.md) shows how help lists the flags of each scope.
- [Candidate Selection](../shell-completion/completion-engine/candidate-selection/README.md) shows how the shell suggests flag names and flag values.

## Description

**The three parts.** Each part answers one question about the flags of a command. The table shows the questions and the time when each part does its work.

| Part | Question | When it works |
|---|---|---|
| Flag scopes | Which flags does this command accept? | When the author declares flags, and again before each parse |
| Flag parsing | Which words are flags, and what are their values? | When the target command starts |
| Flag constraints | Is this combination of flags correct? | In the run sequence, just before the main action |

**The main flow.** The flow goes from the tree to the main action. The author declares flags on the commands of the tree. When the dispatcher finds the [target command](../../terms/target-command/README.md), that command collects its flags into one set. Then the parser reads the other words with this set. The parser sets the flag values and leaves the positional arguments. Last, the [run sequence](../../terms/run-sequence/README.md) checks the constraints before the main action starts.

```mermaid
sequenceDiagram
    participant D as dispatch
    participant S as flag scopes
    participant P as flag parsing
    participant C as flag constraints
    participant M as main action
    D->>S: target command "start"
    S-->>P: merged flag set of "start"
    P->>P: read "--port 80 extra"
    P-->>C: port is set, positional argument is "extra"
    C->>C: required flags and flag groups
    C-->>M: all rules pass
```

**Flag scopes.** A [local flag](../../terms/flag/local-flag/README.md) belongs to one command. A [persistent flag](../../terms/flag/persistent-flag/README.md) applies to its command and to all commands below it. Before a parse, the target command merges its own flags with the persistent flags of its ancestors. A flag that the command declares hides an [inherited flag](../../terms/flag/persistent-flag/inherited-flag/README.md) with the same name. [Flag Scopes](./flag-scopes/README.md) describes the three views of the flags of a command, the process-wide flag set, and the normalization of flag names.

**Flag parsing.** The parser reads the words that dispatch gives to the target command. It takes out the flags and their values, and the words that remain are the positional arguments. A command can change the parse: it can turn the parse off, ignore unknown flags, or change the parse error. [Flag Parsing](./flag-parsing/README.md) describes these options and the warnings for deprecated flags.

**Flag constraints.** A flag can be a required flag, and a flag group can link a set of flags with a rule. The framework checks these constraints after the pre-run hook and before the main action. If a check fails, the main action does not start. [Flag Constraints](./flag-constraints/README.md) describes the three kinds of flag group, the order of the checks, and the error messages.

**Other features that read the flags.** The flags of a command are data for other parts of the framework too. Help lists the declared flags and the inherited flags in two sections. Shell completion suggests flag names, and it uses the required flags and the flag groups to order or hide the suggestions. The dispatcher must also know which flags take a value, so that it does not read a flag value as a command word.

## Conclusion

Flag Handling has three parts in one flow. The scopes decide which flags a command accepts. The parser reads the words with these flags. The constraints check the result before the main action. To learn which flags a command accepts, start with [Flag Scopes](./flag-scopes/README.md). To learn why a command rejects a combination of flags, read [Flag Constraints](./flag-constraints/README.md).
