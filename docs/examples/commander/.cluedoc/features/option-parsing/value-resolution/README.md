---
title: Value Sources
sources:
  - lib/option.js
  - lib/command.js
---

```mermaid
flowchart LR
    IN["default, command line,<br/>environment, implied"] --> PRI["Source Priority<br/>which input wins"]
    PRI --> PROC["Value Processing<br/>text into a value"]
    PROC --> STORE["the value and its value source"]
    STORE --> CHK["Option Checks<br/>mandatory and conflicts"]
    CHK --> FINAL["the final values for the program"]
```

## Abstract

Value resolution sets the final value of each option after the parse loop finds it. One option can get its value from a default, the command line, an environment variable, or a different option. Commander keeps each value together with a *value source* label. The label decides which input has priority. Then [custom parsers](../../../terms/custom-parser/README.md) change the raw text, and two checks guard the result. This paper names these three parts and tells how they work together.

## Introduction

The parse loop sends an event when it finds an option, sometimes with a raw text value. But the command line is only one place where a value can come from. A good tool also reads environment variables and has default values. Also, one option can set the values of different options. When more than one input gives a value, a rule must select one value.

The main concept for the reader is the **value source**. Each option value keeps a label that tells where the value came from. The table shows the labels.

| Value source | Who sets it |
|---|---|
| Default | Commander, from the default value in the declaration |
| Config | Program code only. Commander does not set this label itself. |
| Environment | Commander, from an environment variable |
| Implied | Commander, from a different option |
| Command line | Commander, from the parse loop |

The three parts of value resolution all use these labels. Thus, one concept replaces many special cases.

## Related Work

- Parent: [Option Parsing](../README.md) — the scan that finds an option before Commander sets its value.
- Child: [Source Priority](./source-priority/README.md) — the order of the inputs and the rule that selects one value.
- Child: [Value Processing](./value-processing/README.md) — custom parsers, preset values, fill-in values, and choice lists.
- Child: [Option Checks](./option-checks/README.md) — the mandatory check and the conflict check after the parse.
- The [action handler](../../../terms/action-handler/README.md) that gets the final values: [Action Lifecycle](../../command-model/action-lifecycle/README.md).
- The saved values that each new parse restores: [Dispatch](../../command-model/dispatch/README.md).

## Description

The three parts work on each option, in a fixed order for each [command](../../../terms/command/README.md) on the path of the parse.

```mermaid
sequenceDiagram
    participant D as declaration
    participant L as parse loop
    participant V as value layer
    participant K as option checks
    D->>V: store the default values
    L->>V: command line events
    V->>V: environment values
    V->>V: implied values
    Note over V: each input goes through value processing
    V->>K: the values of the last command and its ancestors
    K-->>V: an error, or the values are final
```

**Source Priority.** Commander applies the inputs in this order: defaults, the command line, the environment, and then implied values. Each later input applies only when the current value has a weaker label. Thus, the command line is the strongest input, and a default is the weakest. See [Source Priority](./source-priority/README.md).

**Value Processing.** Each command line value and each environment value goes through the same steps. A preset value can replace an absent value. A custom parser can change the text into a different type. A choice list can reject a value. If no value exists after these steps, Commander uses a fill-in value. See [Value Processing](./value-processing/README.md).

**Option Checks.** After the last command parses its options, two checks run. A mandatory option must have a value, and two options in conflict must not both have values. The checks examine the command and all its ancestors. See [Option Checks](./option-checks/README.md).

The table shows which part answers each question about a value.

| Question | Part |
|---|---|
| Why did the program get this value and not a different one? | Source Priority |
| Why is the value a number, a list, or "on"? | Value Processing |
| Why did the program stop before the action handler? | Option Checks |

## Conclusion

Value resolution makes one final value from many inputs. The value source label connects its three parts. Source priority selects the input, value processing changes the text, and the option checks guard the result. Start with [Source Priority](./source-priority/README.md), because the other two parts depend on the labels that it sets.
