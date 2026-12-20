---
title: Persistent Flag
sources:
  - command.go
  - shell_completions.go
---

```mermaid
flowchart TD
    R["root: declares --verbose as a persistent flag"] --> S["server: accepts --verbose"]
    S --> T["start: accepts --verbose"]
    R --> C["config: accepts --verbose"]
```

## Abstract

A persistent flag is a flag that applies to the command that declares it and to all commands below that command.

## Introduction

Some flags are for all actions of a program, for example a switch for more output. Without persistent flags, the author must declare such a flag again on each command. A persistent flag on the [root command](../../root-command/README.md) applies to the full program. The Cobra user guide calls such a flag a "global flag". But the help page uses "Global Flags" for the [Inherited Flag](./inherited-flag/README.md) list of each command.

## Related Work

- Parent: [Flag](../README.md) compares the three scopes of a flag.
- Child: [Inherited Flag](./inherited-flag/README.md) defines a persistent flag as a command below sees it.
- Feature papers that use this term:
  - [Command Tree](../../../features/command-tree/README.md)
  - [Inherited Settings](../../../features/command-tree/inherited-settings/README.md)
  - [Lifecycle Hooks](../../../features/execution-and-dispatch/lifecycle-hooks/README.md)
  - [Flag Handling](../../../features/flag-handling/README.md)
  - [Flag Constraints](../../../features/flag-handling/flag-constraints/README.md)
  - [Flag Scopes](../../../features/flag-handling/flag-scopes/README.md)
  - [Help Text](../../../features/help-and-usage/help-text/README.md)

## Description

**Properties.**

- The command that declares a persistent flag shows it in the "Flags" section of its help.
- Each command below shows it in the "Global Flags" section.
- If the author marks a persistent flag as required, each command below also requires it.
- The flags in the process-wide flag set of the program become persistent flags of the root command.

**Different from a persistent hook.** Both words mean "for this command and the commands below". But the two terms collect in different ways:

| | Persistent flag | Persistent hook |
|---|---|---|
| From many ancestors | all of them apply together | by default, only the nearest one runs |
| With traverse run hooks on | no change | all of them run, in a fixed order |

## Conclusion

A persistent flag goes down the full branch below the command that declares it. All of these flags apply together, but only the nearest persistent hook runs by default.
