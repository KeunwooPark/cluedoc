---
title: Error Reporting
sources:
  - command.go
---

```mermaid
flowchart TD
    E["error at the top of the execution"] --> Q1{"Is it a help request?"}
    Q1 -->|"yes"| H["show the help page, report no error"]
    Q1 -->|"no"| Q2{"Did command lookup fail?"}
    Q2 -->|"yes"| L["error message and a hint:
    run the command with --help"]
    Q2 -->|"no"| R["error message,
    then the usage text"]
```

## Abstract

Error reporting decides what the user sees when an execution does not end normally. All errors go back to the top of the execution. There, the framework treats a help request, a failed lookup, and all other errors in three different ways. The author can silence the error message and the usage text, and change the prefix of the error message.

## Introduction

An error can occur at many points: in command lookup, in the parse of the [flags](../../../terms/flag/README.md), in a check, in a hook, or in the main action. If each point showed its own messages, the output would be different each time. Thus, the framework collects all errors at one place and shows them in one standard form.

Some programs show their errors in their own way, for example as structured output. These programs must stop the standard messages. The silence settings let them do this.

## Related Work

- Parent: [Execution & Dispatch](../README.md) shows where errors come from in the full execution.
- [Command Lookup](../command-lookup/README.md) shows the lookup errors.
- [Command Suggestions](../command-suggestions/README.md) shows the suggestions that some error messages carry.
- [Lifecycle Hooks](../lifecycle-hooks/README.md) shows how a hook error stops the run sequence.
- [Help Text](../../help-and-usage/help-text/README.md) shows the content of the usage text and the help page.
- [Flag Parsing](../../flag-handling/flag-parsing/README.md) shows the function that can change a flag error before it reaches this point.

## Description

**Three treatments.** The framework examines each error that reaches the top of the execution. It selects one of three treatments:

| Error | What the user sees | Result of the execution |
|---|---|---|
| A help request, from the help flag or a command that is not runnable | the help page of the [target command](../../../terms/target-command/README.md) | no error |
| A failure of command lookup | the error message and one line that tells the user to run the command with the help flag | the error |
| Any other error | the error message, then the usage text of the target command | the error |

A help request is not a real error. The framework shows the help page also when the author silences errors.

A failed lookup does not show the usage text. At that point, the framework does not know which command the user wanted. Thus, a hint to ask for help is more useful than the usage text of a wrong command.

**The error message.** The framework writes the error message to the error stream. The message starts with a prefix. By default, the prefix is "Error:". The author can set a different prefix on a command. A command uses the prefix of its nearest ancestor that sets one.

**The usage text.** After the error message, the framework shows the usage text of the target command. It writes the usage text to the output stream of the [root command](../../../terms/root-command/README.md), if the author set one. If not, it writes the usage text to the error stream. [Help Text](../../help-and-usage/help-text/README.md) describes the content of the usage text.

**Silence settings.** The author can turn on two silence settings on a command:

- *Silence errors* stops the error message.
- *Silence usage* stops the usage text after an error.

For an error in the run of a command, the framework checks the setting on the target command and on the root command. If either command sets it, the framework obeys it. Thus, a setting on the root command applies to all commands. For a failure of command lookup, the framework checks only the silence errors setting of the command where lookup stopped.

```mermaid
flowchart LR
    ROOT["root command: silence usage on"] --> T["target command: no setting"]
    T --> OUT["error message: shown
    usage text: not shown"]
```

**What the program gets.** In all cases except a help request, the error goes back to the code that started the execution. The program can then select its exit status. The silence settings change only what the framework writes, not the error that it returns.

## Conclusion

Error reporting collects all errors at one point. A help request shows help and is not an error. A failed lookup shows the message and a hint. Other errors show the message and the usage text. The author can silence the message or the usage text, usually one time on the root command. To see what the usage text contains, read [Help Text](../../help-and-usage/help-text/README.md).
