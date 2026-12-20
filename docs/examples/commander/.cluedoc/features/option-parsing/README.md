---
title: Option Parsing
sources:
  - lib/command.js
  - lib/option.js
---

```mermaid
flowchart LR
    DECL["Option Declaration<br/>flags and kinds"] --> LOOP["Parse Loop<br/>classify each word"]
    RULES["Positional Rules<br/>where the scan stops"] -.-> LOOP
    LOOP -- "option events" --> VAL["Value Sources<br/>the final option values"]
    LOOP -- "operands and unknown words" --> NEXT["dispatch and arguments"]
```

## Abstract

Option parsing changes a flat list of words into known options, their values, and the other [operands](../../terms/operand/README.md). The author declares each option with its flags. Then one scan from left to right, the *parse loop*, classifies the words. Two optional rules change where the scan stops. The value layer then sets the final value of each option. This paper names these four parts and tells how they work together.

## Introduction

The operating system gives the program its arguments as plain text words. A word that starts with a dash can have different meanings:

- It can be an option of the current [command](../../terms/command/README.md).
- It can be an option of a [subcommand](../../terms/command/subcommand/README.md) lower in the tree.
- It can be a negative number.
- It can be an unknown option.

The reader must know two ideas. First, the parse loop *classifies* words, but it does not validate them. A subcommand parses the unknown words again later. Second, the parse loop does not calculate option values. It sends an event for each known option, and the value layer sets the final value.

## Related Work

- Parent: [Commander.js](../../README.md) — the place of option parsing in the full flow.
- Child: [Option Declaration](./option-declaration/README.md) — how the flags of an option set its names and its kind.
- Child: [Parse Loop](./parse-loop/README.md) — the scan that classifies each word.
- Child: [Positional Rules](./positional-rules/README.md) — two rules that stop the scan early.
- Child: [Value Sources](./value-resolution/README.md) — how each option gets its final value.
- The walk that runs the parse loop at each level of the tree: [Dispatch](../command-model/dispatch/README.md).
- The operands that the parse loop keeps: [Positional Arguments](../positional-arguments/README.md).
- The options section of the help screen: [Help Content](../help-generation/help-content/README.md).

## Description

Option parsing has two phases. At declaration time, the author describes the options. At parse time, the parse loop and the value layer use these descriptions.

```mermaid
sequenceDiagram
    participant A as author
    participant C as command
    participant L as parse loop
    participant V as value layer
    A->>C: declare the options
    C->>V: store the default values
    L->>L: classify each word
    L->>V: an event for each known option
    V->>V: apply the environment and the implied values
    V-->>C: the final values and their value sources
```

**Option Declaration.** The author writes the flags of an option as one short text: a short flag, a long flag, or both. A mark for a value makes the option a value option, with a required or optional value. A long flag that starts with "no" makes a negatable option. Commander rejects flags that it cannot read and flags that a different option already uses. See [Option Declaration](./option-declaration/README.md).

**Parse Loop.** The parse loop reads the words one time, from left to right. It knows long options, short options, bundles of short options, and options with an equals sign. It puts each word into one of three groups: known options, operands, and unknown words. It stops at a double dash. See [Parse Loop](./parse-loop/README.md).

**Positional Rules.** By default, an option can occur anywhere on the command line. With *positional options*, the options of a command must come before its subcommand. With *pass-through options*, the scan stops at the first operand and sends the other words onward. See [Positional Rules](./positional-rules/README.md).

**Value Sources.** The parse loop only sends events. The value layer turns each event into a stored value with a label for its source. It also reads environment variables, applies [custom parsers](../../terms/custom-parser/README.md), and checks mandatory options and conflicts. See [Value Sources](./value-resolution/README.md).

The table shows which part owns each decision.

| Decision | Part |
|---|---|
| Does this option take a value? | Option Declaration |
| Is this word an option, an operand, or unknown? | Parse Loop |
| Does the scan stop before this subcommand? | Positional Rules |
| Which value does the program finally get? | Value Sources |

## Conclusion

Option parsing is a declaration, a scan, and a value layer. The declaration sets the kind of each option. The scan classifies the words and sends events. The value layer makes the final values. Start with the [Parse Loop](./parse-loop/README.md), because the other parts either feed it or use its result.
