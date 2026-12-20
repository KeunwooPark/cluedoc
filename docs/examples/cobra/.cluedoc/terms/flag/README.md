---
title: Flag
sources:
  - command.go
  - flag_groups.go
  - shell_completions.go
---

| | Local Flag | Persistent Flag | Inherited Flag |
|---|---|---|---|
| Declared on | this command | this command | an ancestor |
| Applies to | this command only | this command and all commands below it | this command, because an ancestor declares it |
| Section in help | "Flags" | "Flags" here, "Global Flags" below | "Global Flags" |
| If set, stops subcommand names in shell completion | yes | no | no |

## Abstract

A flag is a named option, with a long name and an optional one-letter short name, that the user sets on a command.

## Introduction

Each Cobra program uses flags, and each flag has a scope. The scope tells which commands accept the flag. Cobra has three words for scope: local, persistent, and inherited. The words are easy to mix up, because one flag can be persistent on one command and inherited on a different command.

## Related Work

- Parent: [Terms](../README.md) is the index of all terms.
- Child: [Local Flag](./local-flag/README.md) defines a flag for one command only.
- Child: [Persistent Flag](./persistent-flag/README.md) defines a flag for a full branch of the tree.
- Feature papers that use this term:
  - [Command Tree](../../features/command-tree/README.md)
  - [Execution & Dispatch](../../features/execution-and-dispatch/README.md)
  - [Command Lookup](../../features/execution-and-dispatch/command-lookup/README.md)
  - [Error Reporting](../../features/execution-and-dispatch/error-reporting/README.md)
  - [Lifecycle Hooks](../../features/execution-and-dispatch/lifecycle-hooks/README.md)
  - [Flag Handling](../../features/flag-handling/README.md)
  - [Flag Constraints](../../features/flag-handling/flag-constraints/README.md)
  - [Flag Parsing](../../features/flag-handling/flag-parsing/README.md)
  - [Flag Scopes](../../features/flag-handling/flag-scopes/README.md)
  - [Argument Validation](../../features/argument-validation/README.md)
  - [Help & Usage](../../features/help-and-usage/README.md)
  - [Help Command and Flags](../../features/help-and-usage/help-command-and-flags/README.md)
  - [Help Text](../../features/help-and-usage/help-text/README.md)

## Description

**Scope comes from the declaration.** The author declares each flag in one of two sets of a command. These are the local set and the persistent set. Then the position in the tree gives the third view. A persistent flag of a parent is an [Inherited Flag](./persistent-flag/inherited-flag/README.md) for each command below. Thus, the table above compares one flag from three points of view.

**Properties that all flags share.**

- A flag can take a value, or it can be a true-or-false switch that takes no value.
- A flag can be a required flag. If the user does not set it, the command stops before its main action.
- A flag can be a member of a flag group, which is a rule about which flags can occur together.
- A flag can be hidden or deprecated. Then help and shell completion do not show it.

**Not the same as a positional argument.** A positional argument has no name. It is a word that is left after the parser removes all flags and flag values.

## Conclusion

A flag is a named option, and its scope decides which commands accept it. Read the child entries to see the three scopes.
