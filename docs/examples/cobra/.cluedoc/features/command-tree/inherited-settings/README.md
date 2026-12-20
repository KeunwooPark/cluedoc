---
title: Inherited Settings
sources:
  - command.go
  - completions.go
---

```mermaid
flowchart TD
    ROOT["root command: sets the output stream
    and the help template"] --> MID["server: sets the error prefix"]
    MID --> LEAF["start: sets nothing"]
    LEAF -.->|"output stream, help template"| ROOT
    LEAF -.->|"error prefix"| MID
```

## Abstract

Many settings of a command are optional. If a command does not set one, it uses the value of its nearest ancestor that sets it. If no ancestor sets it, the command uses the default of the framework. This *nearest-ancestor rule* lets the author set a value one time near the [root command](../../../terms/root-command/README.md), and all commands below use it. This paper lists the settings that obey this rule and the few settings that use a different rule.

## Introduction

A program usually wants one style for all its commands. All commands write to the same output, show the same help layout, and print errors with the same prefix. If the author must set these values on each command, the work is repeated, and a new command can easily miss one. But some commands need a different value, for example a branch that writes its help in a different layout. The nearest-ancestor rule supports both cases. A value near the root applies to the full tree, and a value lower in the tree applies to its own branch.

## Related Work

- Parent: [Command Tree](../README.md) describes the parent links that the lookup follows.
- [Template Customization](../../help-and-usage/template-customization/README.md) shows the help and usage templates that a branch can replace.
- [Error Reporting](../../execution-and-dispatch/error-reporting/README.md) shows the error prefix and the switches that silence errors and usage text.
- [Completion Directives](../../shell-completion/completion-engine/completion-directives/README.md) shows the default directive, which a command also takes from its ancestors.
- [Flag Scopes](../../flag-handling/flag-scopes/README.md) shows how a [persistent flag](../../../terms/flag/persistent-flag/README.md) goes down a branch.
- [Lifecycle Hooks](../../execution-and-dispatch/lifecycle-hooks/README.md) shows how the nearest persistent hook runs.

## Description

### The nearest-ancestor rule

When the framework needs a setting of a command, it does the steps that follow:

1. It examines the command itself. If the command sets the value, the framework uses it.
2. If not, it goes to the parent and examines it in the same way.
3. It continues up the tree to the root.
4. If no command on the path sets the value, it uses the default of the framework.

The framework does this lookup each time it needs the value. Thus, the result always agrees with the current tree. If the author moves a command to a different parent, the command takes the settings of its new ancestors.

```mermaid
flowchart LR
    C["this command"] -->|"not set"| P["parent"]
    P -->|"not set"| R["root"]
    R -->|"not set"| D["default of the framework"]
    C -->|"set"| U["use this value"]
    P -->|"set"| U
    R -->|"set"| U
```

### Settings that obey the rule

| Setting | Default when no command sets it |
|---|---|
| Input stream | the standard input of the process |
| Output stream | the standard output of the process |
| Error stream | the standard error of the process |
| Usage template and usage function | the built-in usage text |
| Help template and help function | the built-in help page |
| Version template | the built-in version line |
| Function that changes flag errors | the flag error stays as it is |
| Prefix of error messages | "Error:" |
| Default directive for shell completion | the default behavior of the shell |

A command can read its output stream in two forms. One form falls back to the standard output, and the other form falls back to the standard error. Both forms first follow the nearest-ancestor rule.

### Settings that use a different rule

Some settings that also concern the full tree do not use the nearest-ancestor rule:

- **The context of the run.** The author can give a context to the root command when the program starts. If the [target command](../../../terms/target-command/README.md) has no context of its own, it gets the context of the root. The commands between the root and the target command do not take part.
- **Silence of errors and usage text.** The framework examines only the target command and the root command. If either of them silences the output, the framework does not show it. A command in the middle of the path has no effect.
- **The normalization function of flag names.** When the author sets this function on a command, the framework copies it down to all commands below. It also copies it to each child that the author adds later. This is a push down the tree, not a lookup up the tree.
- **Persistent flags and persistent hooks.** These go down a branch with their own rules. [Flag Scopes](../../flag-handling/flag-scopes/README.md) and [Lifecycle Hooks](../../execution-and-dispatch/lifecycle-hooks/README.md) describe them.

```mermaid
flowchart TD
    R["root: context, silence switch"] --> M["server: no effect on
    context or silence"]
    M --> T["start (target command)"]
    R -.->|"context, if start has none"| T
    R -.->|"silence"| T
```

### Program-wide options are not settings of the tree

The options for case-insensitive matching, prefix matching, sorting of commands, and traverse run hooks are not settings of a command. They apply to the full program, wherever the author sets them. Thus, a branch cannot have its own value for them.

## Conclusion

A command that does not set a value takes it from its nearest ancestor. This rule applies to the streams, the help and usage templates, the version template, the flag error function, the error prefix, and the default completion directive. Set these values one time on the root command, and change them on a branch only where that branch must differ. The context and the silence switches come from the root or the target command only. To see the templates that a branch can replace, read [Template Customization](../../help-and-usage/template-customization/README.md).
