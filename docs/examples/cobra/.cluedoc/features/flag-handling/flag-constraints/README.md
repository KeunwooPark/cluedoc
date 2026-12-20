---
title: Flag Constraints
sources:
  - command.go
  - flag_groups.go
  - shell_completions.go
---

```mermaid
flowchart LR
    PRE["pre-run hook"] --> REQ{"Are all required flags set?"}
    REQ -->|"no"| E1["error: names of all missing flags"]
    REQ -->|"yes"| GRP{"Do all flag groups obey their rules?"}
    GRP -->|"no"| E2["error: the first group that fails"]
    GRP -->|"yes"| MAIN["main action"]
```

## Abstract

A flag constraint is a rule about which [flags](../../../terms/flag/README.md) the user must set, or can set together. Cobra has two kinds of constraint. A *required flag* is a flag that the user must set. A *flag group* links a set of flags with one of three rules. The framework checks the constraints in the [run sequence](../../../terms/run-sequence/README.md), after the pre-run hook and before the main action. If a check fails, the main action does not start.

## Introduction

Real programs have rules about their flags. A "deploy" command can need a target environment. A command can accept a user name and a password only together. Two output formats can exclude each other. Without a framework, each main action must check these rules and write its own error message.

Cobra lets the author declare these rules. The framework then checks them at one fixed point for all commands, and it writes one standard message for each type of failure. The same declarations also help shell completion to order its suggestions.

## Related Work

- Parent: [Flag Handling](../README.md) shows how scopes, parsing, and constraints work together.
- [Flag Parsing](../flag-parsing/README.md) shows how the parser sets the flag values that these checks examine.
- [Flag Scopes](../flag-scopes/README.md) shows how a persistent flag reaches the commands below.
- [Lifecycle Hooks](../../execution-and-dispatch/lifecycle-hooks/README.md) shows the full run sequence around these checks.
- [Candidate Selection](../../shell-completion/completion-engine/candidate-selection/README.md) shows how shell completion uses the required flags and the flag groups.

## Description

**Required flags.** The author can mark a [local flag](../../../terms/flag/local-flag/README.md) or a [persistent flag](../../../terms/flag/persistent-flag/README.md) as a required flag. The mark is on the flag itself. Thus, a required persistent flag is also required on each command below the command that declares it. The framework checks all flags in the merged flag set of the [target command](../../../terms/target-command/README.md). It collects each required flag that the user did not set. If one or more flags are missing, the command stops. The error message gives the names of all missing flags, not only the first one.

**Flag groups.** A flag group links two or more flags of one command with a rule. There are three types of rule:

| Group | The rule | It fails when |
|---|---|---|
| Required together | If the user sets one flag, the user must set all flags. | Some flags are set, and some are not set. |
| One required | The user must set one or more flags. | No flag is set. |
| Mutually exclusive | The user can set one flag or no flag. | Two or more flags are set. |

One flag can be a member of many groups. A group can also contain an inherited flag, because the framework declares the group on the merged flag set.

**Declare the flags first.** The author must declare all flags of a group before the group itself. If a name in a group is not a known flag, the program stops with an error at the declaration. Thus, the author finds a wrong name at once, and not when a user runs the command. The check of a group in the run sequence uses a group only when all its flags are in the merged flag set.

**The order of the checks.** The framework checks the constraints in the order that follows:

1. The required flags.
2. The "required together" groups.
3. The "one required" groups.
4. The "mutually exclusive" groups.

In each type of group, the framework examines the groups in a fixed sorted order. It stops at the first group that fails. Thus, the user sees one group error at a time, and the same input always gives the same error.

```mermaid
sequenceDiagram
    participant U as user input
    participant C as checks
    U->>C: --user alice --json --yaml
    C->>C: required flags: all set
    C->>C: required together [user password]: password is missing
    C-->>U: error, the group and the missing flag "password"
    Note over C: the later groups are not checked
```

**Error messages.** Each type of failure has its own message:

- For required flags, the message names all the required flags that are not set.
- For a "required together" group, the message names the group and the flags of the group that are missing.
- For a "one required" group, the message names the group and tells that one of its flags is necessary.
- For a "mutually exclusive" group, the message names the group and the flags that the user set together.

**When the checks do not occur.** If the command turns off flag parsing, the framework does not check required flags or flag groups. The checks also do not occur if an earlier step stops the command, for example the argument check or a hook that returns an error.

**Effect on shell completion.** Shell completion reads the same declarations. It suggests required flags first, and it changes the suggestions for the flag groups. [Candidate Selection](../../shell-completion/completion-engine/candidate-selection/README.md) describes these rules.

## Conclusion

The author declares required flags and flag groups, and the framework checks them just before the main action. The required flags come first, then the three types of group in a fixed order. A failure stops the command with a standard message. To see the full order of steps around these checks, read [Lifecycle Hooks](../../execution-and-dispatch/lifecycle-hooks/README.md).
