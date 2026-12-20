---
title: Local Flag
aliases: [non-persistent flag]
sources:
  - command.go
  - completions.go
---

```mermaid
flowchart TD
    P["server: declares --port as a local flag"] --> C["start: does not accept --port"]
    F["Flag"] --> L["Local Flag"]
    F --> PF["Persistent Flag"]
```

## Abstract

A local flag is a flag that applies only to the command that declares it, and not to the commands below that command.

## Introduction

Most flags belong to one action only, for example the path of an output file for one command. A local flag keeps such a flag out of the rest of the tree. Some people say "non-persistent flag" for a local flag. Do not confuse the term with the "Flags" section of help, which also lists the persistent flags that the command declares.

## Related Work

- Parent: [Flag](../README.md) compares the three scopes of a flag.
- Feature papers that use this term:
  - [Command Lookup](../../../features/execution-and-dispatch/command-lookup/README.md)
  - [Flag Handling](../../../features/flag-handling/README.md)
  - [Flag Constraints](../../../features/flag-handling/flag-constraints/README.md)
  - [Flag Scopes](../../../features/flag-handling/flag-scopes/README.md)
  - [Help Text](../../../features/help-and-usage/help-text/README.md)
  - [Candidate Selection](../../../features/shell-completion/completion-engine/candidate-selection/README.md)

## Description

**Which command parses it.** By default, only the [target command](../../target-command/README.md) parses flags. Thus, a local flag of a parent is an unknown flag when the user runs a child. If the root command turns on traverse children, each parent parses the flags before the next command word. Then a local flag of a parent works before the name of a child.

**Same name as an inherited flag.** If the two flags have the same name, the local flag hides the inherited flag on that command.

**Effect on shell completion.** If the user already set a local flag, the shell does not suggest subcommand names. This rule does not apply when traverse children is on.

**Different from a local hook.** A local hook also applies to one command only. But a hook is a function that runs, and a flag is an option that the user sets.

## Conclusion

A local flag stays on one command. If a flag must also work on the commands below, declare it as a persistent flag.
