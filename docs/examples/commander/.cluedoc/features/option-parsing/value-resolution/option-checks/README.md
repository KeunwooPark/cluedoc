---
title: Option Checks
sources:
  - lib/command.js
  - lib/option.js
---

```mermaid
flowchart TD
    P["the last command parsed its options"] --> H{"help option given?"}
    H -- yes --> HELP["show help, no checks"]
    H -- no --> M{"each mandatory<br/>option has a value?"}
    M -- no --> FAIL1["error: required option not given"]
    M -- yes --> K{"two options in conflict<br/>have values?"}
    K -- yes --> FAIL2["error: options in conflict"]
    K -- no --> OK["the values are final"]
```

## Abstract

The option checks are two checks that guard the final option values. The mandatory check makes sure that each mandatory option has a value. The conflict check makes sure that two options in conflict do not both have values. The checks run one time, after the last [command](../../../../terms/command/README.md) parses its options. They examine that command and all its ancestors.

## Introduction

Some rules are about the full set of options, not about one value. A tool can need a value for an option, but it can take that value from the command line, the environment, or a default. A tool can also have two options that must not occur together, for example "quiet" and "verbose". Commander cannot check these rules while the parse loop scans. It must wait until all inputs have applied.

Thus, the checks run after the parse of the last command, and before the [action handler](../../../../terms/action-handler/README.md). They read the values and the value source labels of the full active branch of the tree.

## Related Work

- Parent: [Value Sources](../README.md) — the parts of value resolution and the value source labels.
- The labels that the conflict check reads: [Source Priority](../source-priority/README.md).
- The declaration of the mandatory flag and the conflict rule: [Option Declaration](../../option-declaration/README.md).
- The walk that decides which command is the last command: [Dispatch](../../../command-model/dispatch/README.md).
- The same checks before a child process starts: [External Subcommands](../../../command-model/external-subcommands/README.md).
- The error codes of the two failures: [Error Types](../../../error-handling/error-types/README.md).

## Description

**When the checks run.** The checks run in the last command of the parse, after it parses its options. Before the checks, Commander looks for the help option. If the user gave it, Commander shows help and does not run the checks. Thus, a user can always see the help screen, also when a mandatory option has no value. For an external [subcommand](../../../../terms/command/subcommand/README.md), the parent runs the same checks before it starts the child process.

**The mandatory check.** A *mandatory option* must have a value after the parse. The check looks only at the slot, not at the source of the value. Thus, these inputs are all sufficient:

- A value on the command line.
- A value from an environment variable.
- A default value, or a value that program code set.

If the slot is empty, Commander reports a "required option not given" error that shows the flags of the option.

**The conflict check.** A *conflict rule* names options that must not have values together. An option can name one or more other options in its conflict rule. The check uses these rules:

- An option counts only if it has a value.
- A value with the default label does not count. Thus, a default value never causes a conflict.
- Values from the command line, the environment, an implied value, or program code all count.

If two options in conflict both count, Commander reports an error that names both options.

```mermaid
flowchart LR
    A["option with a conflict rule"] --> V{"has a value<br/>that is not a default?"}
    V -- no --> SKIP["no conflict"]
    V -- yes --> B{"a named option has a value<br/>that is not a default?"}
    B -- no --> SKIP
    B -- yes --> ERR["error: options in conflict"]
```

**Clear names in the conflict message.** The message names each option by its flags. If a value came from an environment variable, the message names the variable, not the option. A negatable option and its positive option share one slot. For this case, Commander compares the value with the value that the negatable option gives. Then it names the option that probably gave the value.

**The full active branch.** Both checks examine the last command and each of its ancestors. Each command checks only its own options. Thus, a mandatory option on the [root command](../../../../terms/command/root-command/README.md) also applies when a subcommand runs.

## Conclusion

The option checks guard the result of the value layer. The mandatory check needs a value from any input. The conflict check ignores default values and names the true source of each value. Both checks cover the full active branch and run after the help option. To see where the labels come from, read [Source Priority](../source-priority/README.md).
