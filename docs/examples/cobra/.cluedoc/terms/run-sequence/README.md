---
title: Run Sequence
aliases: [command lifecycle, hook order]
sources:
  - command.go
  - cobra.go
---

```mermaid
flowchart LR
    I["start functions"] --> A["argument check"]
    A --> PP["persistent pre-run hook"]
    PP --> P["pre-run hook"]
    P --> F["flag checks"]
    F --> M["main action"]
    M --> Q["post-run hook"]
    Q --> PQ["persistent post-run hook"]
    PQ --> E["end functions"]
```

## Abstract

The run sequence is the fixed order of checks, hooks, and the main action when the [target command](../target-command/README.md) runs.

## Introduction

Many papers must tell when a step occurs, for example the check of a required flag. The run sequence is the common reference for these papers. People also call it the "command lifecycle" or the "hook order".

## Related Work

- Parent: [Terms](../README.md) is the index of all terms.
- Feature papers that use this term:
  - [Execution & Dispatch](../../features/execution-and-dispatch/README.md)
  - [Lifecycle Hooks](../../features/execution-and-dispatch/lifecycle-hooks/README.md)
  - [Flag Handling](../../features/flag-handling/README.md)
  - [Flag Constraints](../../features/flag-handling/flag-constraints/README.md)
  - [Argument Validation](../../features/argument-validation/README.md)
  - [Help Command and Flags](../../features/help-and-usage/help-command-and-flags/README.md)
  - [Help Text](../../features/help-and-usage/help-text/README.md)

## Description

**What is not in it.** Some steps occur before the run sequence: dispatch, the parse of the flags, and the checks for help and version. If one of them stops the command, the run sequence does not start. The run sequence also does not start for a command that is not runnable.

**How it stops.** If a check, a hook, or the main action returns an error, the later steps do not occur. But the end functions always run when the start functions ran.

## Conclusion

The run sequence is one fixed order. If you know where a step is in this order, you know which steps occur before it.
