---
title: Flag Scopes
sources:
  - command.go
---

```mermaid
flowchart LR
    subgraph DECL ["declared flags"]
    L["local flags"]
    P["own persistent flags"]
    end
    I["inherited flags
    (persistent flags of ancestors)"]
    L --> M["merged flag set"]
    P --> M
    I --> M
    M --> PARSER["the parser"]
```

## Abstract

The scope of a [flag](../../../terms/flag/README.md) tells which commands accept it. Each command declares flags in two sets: a local set and a persistent set. Before a parse, the command merges these flags with the persistent flags of its ancestors into one set. This paper describes the three views of the flags of a command, the rule when two flags have the same name, the process-wide flag set, and the normalization of flag names.

## Introduction

A program has flags for one action and flags for all actions. Without scopes, the author must declare a general flag, such as a switch for more output, on each command. Cobra solves this problem with two sets on each command. The author puts a flag for one command in the local set. The author puts a flag for a full branch in the persistent set.

But the parser needs one set, not many. Help also needs to know where each flag comes from, because it lists the flags in two sections. Thus, the framework keeps the declarations apart and makes different views of them.

## Related Work

- Parent: [Flag Handling](../README.md) shows how scopes, parsing, and constraints work together.
- [Flag Parsing](../flag-parsing/README.md) shows how the parser uses the merged flag set.
- [Flag Constraints](../flag-constraints/README.md) shows how a required persistent flag applies to the commands below.
- [Inherited Settings](../../command-tree/inherited-settings/README.md) shows the other settings that go down the tree from parent to child.
- [Help Text](../../help-and-usage/help-text/README.md) shows the "Flags" and "Global Flags" sections, which use the views in this paper.
- [Local Flag](../../../terms/flag/local-flag/README.md), [Persistent Flag](../../../terms/flag/persistent-flag/README.md), and [Inherited Flag](../../../terms/flag/persistent-flag/inherited-flag/README.md) define the three scopes.

## Description

**Three views of the flags of a command.** The framework shows the flags of a command in three views:

- The *declared flags* are the flags that the command declares itself. This view contains each [local flag](../../../terms/flag/local-flag/README.md) and each [persistent flag](../../../terms/flag/persistent-flag/README.md) of the command.
- The [inherited flags](../../../terms/flag/persistent-flag/inherited-flag/README.md) are the persistent flags that come from the ancestors of the command.
- The *merged flag set* contains the declared flags and the inherited flags. The parser uses this set.

```mermaid
flowchart TD
    R["root: persistent --verbose"] --> S["server: persistent --config, local --port"]
    S --> T["start: local --force"]
    T --> V["start
    declared: --force
    inherited: --verbose, --config
    merged: --force, --verbose, --config"]
```

**How the merge works.** The framework walks up from the parent to the [root command](../../../terms/root-command/README.md). It collects the persistent flags of each ancestor. Then it adds the own persistent flags and the collected flags to the flag set of the command. The framework adds a flag only if the set has no flag with that name yet. The framework does the merge again before each parse and before each view. Thus, a persistent flag that an ancestor declares later also arrives.

**The same name in two scopes.** Because the merge adds only new names, the first flag with a name stays. The result is the rules that follow:

- If the command declares a flag with the same name as an inherited flag, the declared flag hides the inherited flag. The inherited view then does not show the hidden flag.
- If two ancestors declare a persistent flag with the same name, the flag of the nearer ancestor hides the flag of the farther ancestor.

```mermaid
flowchart TD
    R["root: persistent --output"] --> S["server: local --output"]
    S --> X["on server: the local --output applies"]
    R --> C["config: no --output"]
    C --> Y["on config: the persistent --output of root applies"]
```

**The process-wide flag set.** A program can also register flags in one process-wide flag set, outside the command tree. When the framework merges flags, it adds these flags to the persistent flags of the root command. Thus, they apply to all commands, and help shows them as inherited flags below the root.

**Normalization of flag names.** A program can set a *normalization function* on a command. This function changes different spellings of a flag name into one name. For example, it can make "dry_run" and "dry-run" the same flag. The function applies to the command and to all its children, also to children that the author adds later. The views of the flags use the same function. A flag can also have a short name of one letter in addition to its full name.

## Conclusion

A command accepts its declared flags and the persistent flags of all its ancestors. The merge keeps the first flag for each name, so a nearer declaration hides a farther one. The process-wide flag set joins the persistent flags of the root command. To see how the parser uses the merged flag set, read [Flag Parsing](../flag-parsing/README.md).
