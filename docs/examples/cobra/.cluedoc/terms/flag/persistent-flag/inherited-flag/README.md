---
title: Inherited Flag
aliases: [global flag]
sources:
  - command.go
---

```mermaid
flowchart LR
    R["root: persistent --verbose"] --> S["server: persistent --config"]
    S --> T["start"]
    T --> V["inherited flags of start:
    --verbose, --config"]
```

## Abstract

An inherited flag is a persistent flag that a command gets from one of its ancestors.

## Introduction

An inherited flag is not a different type of flag. It is a persistent flag, as a command below the declaring command sees it. The term matters because help and shell completion list these flags apart from the flags that the command declares. The help page calls them "Global Flags", and thus people also say "global flag".

## Related Work

- Parent: [Persistent Flag](../README.md) defines the flag that the ancestor declares.
- Feature papers that use this term:
  - [Flag Handling](../../../../features/flag-handling/README.md)
  - [Flag Scopes](../../../../features/flag-handling/flag-scopes/README.md)
  - [Document Generation](../../../../features/help-and-usage/document-generation/README.md)
  - [Help Text](../../../../features/help-and-usage/help-text/README.md)
  - [Candidate Selection](../../../../features/shell-completion/completion-engine/candidate-selection/README.md)

## Description

**How a command gets them.** The framework collects the persistent flags of the parent, the grandparent, and so on to the root. A local flag with the same name hides the inherited flag on that command.

**Inherited is relative.** One flag is a persistent flag on the command that declares it. The same flag is an inherited flag on each command below. Thus, the root command never has inherited flags.

**Where they show.** Help lists the inherited flags in the "Global Flags" section. Shell completion suggests them together with the flags that the command declares.

## Conclusion

An inherited flag is a persistent flag of an ancestor, as a command below sees it.
