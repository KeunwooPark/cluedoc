---
title: Value Processing
sources:
  - lib/command.js
  - lib/option.js
---

```mermaid
flowchart TD
    RAW["raw value"] --> PRE{"value is absent and<br/>a preset value exists?"}
    PRE -- yes --> USEP["use the preset value"]
    PRE -- no --> HAS
    USEP --> HAS{"a custom parser exists?"}
    HAS -- yes --> PROC["parse with the previous value"]
    HAS -- no --> VARI{"variadic option?"}
    VARI -- yes --> COLL["add to the list"]
    VARI -- no --> ASIS["use the value as it is"]
    PROC --> FILL{"still no value?"}
    COLL --> FILL
    ASIS --> FILL
    FILL -- yes --> SET["fill in on or off"]
    FILL -- no --> DONE["store with the value source"]
    SET --> DONE
```

## Abstract

Value processing changes one raw input of an option into the value that Commander stores. The input comes from the command line or from an environment variable. A preset value can replace an absent value. A [custom parser](../../../../terms/custom-parser/README.md) can change the text into a different type, and a choice list can reject it. A variadic option collects its values into a list. If no value exists at the end, Commander uses a fill-in value.

## Introduction

Raw input is text, or no text at all. A program often needs a number, a list, or a value from a fixed set. Some options also occur without a value, for example a boolean option. The program still needs a clear value for them.

Value processing runs the same steps for every command line value and every environment value. It does not run on default values or implied values. Those values are already in their final form.

## Related Work

- Parent: [Value Sources](../README.md) — the parts of value resolution and the value source labels.
- The rule that selects which input gets to this step: [Source Priority](../source-priority/README.md).
- The same custom parser and choice list for arguments: [Positional Arguments](../../../positional-arguments/README.md).
- The declaration of the preset value, the custom parser, and the choice list: [Option Declaration](../../option-declaration/README.md).
- The message when a custom parser or a choice list rejects a value: [Error Types](../../../error-handling/error-types/README.md).

## Description

**Preset values.** Some options can occur without a value. Examples are a boolean option, a negatable option, and an option with an optional value but no value. For these options, a *preset value* can replace the absent value. The custom parser then also runs on the preset value.

**A custom parser changes text into a value.** An option can have a custom parser. The custom parser gets two values: the raw text and the previous value of the option. Thus, a repeated option can add to a total or to a list. On the first use, the previous value is the default value, if the option has one.

```mermaid
sequenceDiagram
    participant U as command line
    participant P as custom parser
    participant S as option slot
    Note over S: default value: 0
    U->>P: --verbose
    P->>S: 0 plus 1 is 1
    U->>P: --verbose
    P->>S: 1 plus 1 is 2
```

**Variadic options collect a list.** For a variadic option without a custom parser, Commander collects the values into a list. The first new value replaces the default value with a new list. Each later value goes at the end of the list.

**A choice list limits the values.** An option can have a fixed list of permitted values. If a value is not in the list, Commander rejects it with an invalid value error. The message shows the permitted values. The choice list operates as a custom parser, thus it uses the same error path. For a variadic option, the choice list also collects the values into a list.

**Fill-in values.** If there is still no value after these steps, Commander uses a fill-in value. The table shows the fill-in value for each kind of option.

| Kind of option | Fill-in value |
|---|---|
| Negatable option | Off |
| Boolean option | On |
| Option with an optional value, given without a value | On |

**Errors from a custom parser.** A custom parser can reject a value with an invalid value error. Commander catches this error and adds the option and the value to the message. For an environment value, the message also names the environment variable. If the custom parser throws a different error, Commander does not catch it.

## Conclusion

Value processing is a short, fixed path for each raw input. A preset value fills an absent value. A custom parser or a choice list changes or rejects the text, and a variadic option collects a list. A fill-in value makes sure that each option that occurs has a value. To see which input reaches this path, read [Source Priority](../source-priority/README.md).
