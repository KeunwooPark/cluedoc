---
title: Source Priority
sources:
  - lib/command.js
  - lib/option.js
---

```mermaid
flowchart LR
    L1["default"] -->|"lowest"| L2["config"]
    L2 --> L3["environment"]
    L3 --> L4["command line"]
    L4 -->|"highest"| WIN["the command line value has priority"]
    IMP["implied"] -. "fills only an empty slot<br/>or a default or implied slot" .-> L1
```

## Abstract

Source priority is the rule that selects one value when more than one input gives a value to an option. Commander applies the inputs in a fixed order. Each input checks the value source label of the current value before it writes. Thus, the command line has priority over the environment, and the environment has priority over a default. An implied value fills only a slot that no real input set.

## Introduction

A tool can take the same setting from three places: a default, an environment variable, and the command line. Users expect the command line to win, then the environment, then the default. Program code can also set a value before the parse, for example from a configuration file. With the config label, that value has priority over a default, but not over the environment or the command line.

Commander does not compare the inputs directly. It applies them one after the other, and each input reads the label of the value that is already in the slot. This paper describes that order and the label rules.

## Related Work

- Parent: [Value Sources](../README.md) — the parts of value resolution and the value source labels.
- The steps that each value goes through after it wins: [Value Processing](../value-processing/README.md).
- The checks that read the labels after the parse: [Option Checks](../option-checks/README.md).
- The scan that sends the command line values: [Parse Loop](../../parse-loop/README.md).
- The default value and the environment variable in the help screen: [Help Content](../../../help-generation/help-content/README.md).

## Description

**The order of the inputs.** The inputs apply in this sequence for each [command](../../../../terms/command/README.md):

1. When the author declares an option with a default value, Commander stores that value with the default label.
2. The parse loop sends the command line values. A command line value always replaces the earlier value.
3. Commander reads the environment variables. An environment value applies only if the slot is empty or has a default, config, or environment label.
4. Commander applies the implied values. An implied value applies only if the slot is empty or has a default or implied label.

Each command does steps 2 to 4 at its own level, before dispatch goes down one level. Thus, a parent has its final values before its [subcommand](../../../../terms/command/subcommand/README.md) parses.

```mermaid
flowchart TD
    SLOT["the current value and its label"] --> ENV{"environment variable set?"}
    ENV -- no --> IMPQ
    ENV -- yes --> ENVQ{"label is empty, default,<br/>config, or environment?"}
    ENVQ -- yes --> ENVW["write the environment value"]
    ENVQ -- no --> IMPQ
    ENVW --> IMPQ{"an implied value<br/>for this slot?"}
    IMPQ -- no --> DONE["keep the value"]
    IMPQ -- yes --> IMPL{"label is empty,<br/>default, or implied?"}
    IMPL -- yes --> IMPW["write the implied value"]
    IMPL -- no --> DONE
    IMPW --> DONE
```

**Results of these rules.** The order gives these results:

- The command line is the strongest input. An environment value applies only when the command line did not give a value.
- A value that program code sets with the config label is safe from implied values. An environment value can still replace it.
- A value that program code sets without a known label is safe from environment values and implied values.
- Default values are the weakest input. They make sure that an option has a value when no other input gives one.

**Environment variables for boolean options.** For a boolean option or a negatable option, Commander examines only if the environment variable exists. It does not read the text of the variable. Thus, any value has the same effect as the option on the command line, also an empty value. For an option with an optional value, Commander always uses the text of the variable as the value.

Commander reads the environment after the command line. Because of this order, a [custom parser](../../../../terms/custom-parser/README.md) never runs on both a command line value and an environment value of one option in one parse.

**Implied values.** An option can declare values for other options. Commander applies these implied values only when the first option has a value from a real input. A default value and an implied value are not real inputs for this rule. Commander does not run the custom parser on an implied value.

A negatable option and its positive option share one slot. Thus, the value alone does not tell which option set it. Commander compares the value with the value that the negatable option gives. Then it applies only the implied values of the option that probably gave the value.

## Conclusion

Source priority is an order of inputs plus a label check before each write. The command line wins over the environment, the environment wins over the default, and implied values fill only weak slots. Next, read [Value Processing](../value-processing/README.md) to see how the text that wins becomes a value.
