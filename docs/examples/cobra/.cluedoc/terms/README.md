---
title: Terms
---

```mermaid
flowchart TD
    T["Terms"]
    T --> F["Flag"]
    F --> L["Local Flag"]
    F --> P["Persistent Flag"]
    P --> I["Inherited Flag"]
    T --> R["Root Command"]
    T --> G["Target Command"]
    T --> S["Run Sequence"]
```

## Abstract

This index lists the words that have a specific meaning in the Cobra papers. Each entry defines one term and tells how it is different from the terms that are near it.

## Introduction

Cobra uses some common words with a narrow meaning. For example, "local" and "persistent" tell the scope of a flag. But a persistent hook has different rules from a persistent flag. Also, "the command" can mean the root of the tree or the command that dispatch selects. The feature papers use each term in one meaning only, and they link to these entries.

## Related Work

- [Cobra](../README.md) is the root paper. It gives the overview of the framework.
- [Flag](./flag/README.md) is the top entry for the flag terms, and it compares the three scopes of a flag.
- [Root Command](./root-command/README.md) defines the top node of the command tree.
- [Target Command](./target-command/README.md) defines the command that dispatch selects.
- [Run Sequence](./run-sequence/README.md) defines the fixed order of steps when a command runs.

## Description

The term tree has four top-level entries. Only the flag terms have narrower entries, because the scope of a flag has three easy-to-confuse forms.

**Flag terms.**

- [Flag](./flag/README.md): a named option that the user sets on a command.
- [Local Flag](./flag/local-flag/README.md): a flag that applies only to the command that declares it.
- [Persistent Flag](./flag/persistent-flag/README.md): a flag that applies to the command that declares it and to all commands below it.
- [Inherited Flag](./flag/persistent-flag/inherited-flag/README.md): a persistent flag that a command gets from one of its ancestors.

**Command terms.**

- [Root Command](./root-command/README.md): the top node of the command tree. It is the program itself.
- [Target Command](./target-command/README.md): the command that dispatch selects to run for one line of words.

**Execution terms.**

- [Run Sequence](./run-sequence/README.md): the fixed order of checks, hooks, and the main action when the target command runs.

## Conclusion

When a paper uses one of these words, it uses the meaning in the entry. Start with [Flag](./flag/README.md) if you want to know which flags a command accepts. Start with [Target Command](./target-command/README.md) if you want to know which command runs.
