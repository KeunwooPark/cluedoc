---
title: Hook
aliases: [lifecycle hook, life cycle event listener]
sources:
  - lib/command.js
---

```mermaid
flowchart LR
    PS["pre-subcommand hook<br/>on the parent"] --> PA["pre-action hook"]
    PA --> AH["action handler"]
    AH --> PO["post-action hook"]
```

## Abstract

A hook is a function of the author that runs at a fixed point: before a subcommand, or before or after an action handler.

## Introduction

Hooks let an author put shared setup and cleanup code on one command, often the root command. The code then runs for every command below it. People also say "lifecycle hook".

## Related Work

- Parent: [Terms](../README.md) — the index of all entries.
- Easy to confuse with: [Action Handler](../action-handler/README.md).
- Feature papers that use the term:
  - [Command Model](../../features/command-model/README.md)
  - [Action Lifecycle](../../features/command-model/action-lifecycle/README.md)
  - [Dispatch](../../features/command-model/dispatch/README.md)

## Description

**Three hook points.**

| Hook point | Where Commander finds the hooks | What the hook gets |
|---|---|---|
| Pre-subcommand | Only on the parent that dispatches | The parent and the subcommand |
| Pre-action | On the command that runs and on all its ancestors | The command that has the hook and the command that runs |
| Post-action | On the command that runs and on all its ancestors | The command that has the hook and the command that runs |

**Properties.**

- A command can have many hooks for one point.
- Pre-action hooks run from the root command down, in the order that the author adds them. Post-action hooks run in the exact opposite order.
- A hook can return a promise. Then Commander waits for it before the next step.
- Pre-action and post-action hooks run only when the command that runs has an action handler.

**Difference from an action handler.** The action handler does the main task of one command, and it gets the arguments. A hook does a shared task around the action handler, and it gets only commands.

## Conclusion

A hook is shared code around the action handler, and the order of the hooks nests like a set of brackets.
