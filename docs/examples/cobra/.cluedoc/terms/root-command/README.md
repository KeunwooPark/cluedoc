---
title: Root Command
aliases: [root]
sources:
  - command.go
  - args.go
  - completions.go
---

```mermaid
flowchart TD
    R["app: the root command"]
    R --> S["server"]
    R --> C["config"]
    R --> H["help: added by the framework"]
    R --> CP["completion: added by the framework"]
    S --> T["start"]
```

## Abstract

The root command is the top node of the command tree, and it represents the program itself.

## Introduction

Each Cobra program has exactly one root command. Its name is the program name in help, in usage lines, and in completion scripts. Many settings have an effect only when the author sets them on the root command. Thus, the author must know which node is the root, and which settings belong there.

## Related Work

- Parent: [Terms](../README.md) is the index of all terms.
- Feature papers that use this term:
  - [Command Tree](../../features/command-tree/README.md)
  - [Command Names](../../features/command-tree/command-names/README.md)
  - [Command Visibility and Groups](../../features/command-tree/command-visibility-and-groups/README.md)
  - [Inherited Settings](../../features/command-tree/inherited-settings/README.md)
  - [Execution & Dispatch](../../features/execution-and-dispatch/README.md)
  - [Command Lookup](../../features/execution-and-dispatch/command-lookup/README.md)
  - [Command Suggestions](../../features/execution-and-dispatch/command-suggestions/README.md)
  - [Error Reporting](../../features/execution-and-dispatch/error-reporting/README.md)
  - [Lifecycle Hooks](../../features/execution-and-dispatch/lifecycle-hooks/README.md)
  - [Flag Scopes](../../features/flag-handling/flag-scopes/README.md)
  - [Argument Validation](../../features/argument-validation/README.md)
  - [Help & Usage](../../features/help-and-usage/README.md)
  - [Help Command and Flags](../../features/help-and-usage/help-command-and-flags/README.md)
  - [Template Customization](../../features/help-and-usage/template-customization/README.md)
  - [Shell Completion](../../features/shell-completion/README.md)
  - [Completion Engine](../../features/shell-completion/completion-engine/README.md)
  - [Active Help](../../features/shell-completion/completion-engine/active-help/README.md)
  - [Completion Directives](../../features/shell-completion/completion-engine/completion-directives/README.md)
  - [Completion Scripts](../../features/shell-completion/completion-scripts/README.md)

## Description

**What only the root command does.**

- Execution always starts at the root command, also when the author starts a different command.
- The framework adds the help command and the completion command to the root command.
- The traverse children strategy has an effect only when the root command turns it on.
- If the root command silences errors or usage text, the silence applies to all commands.
- The default argument check rejects an unknown command word only at the root command.
- A context that the author gives to the root command goes to the target command, if that command has no context.

**Different from the [target command](../target-command/README.md).** The root command is a fixed node. The target command changes with each line of words. In a program with no subcommands, the root command is also the target command.

## Conclusion

The root command is the program. Put the settings for the full program on it.
