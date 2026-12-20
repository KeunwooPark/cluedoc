---
title: Option Declaration
sources:
  - lib/option.js
  - lib/command.js
---

```mermaid
flowchart TD
    FLAGS["the flags text"] --> SPLIT["split into a short flag and a long flag"]
    SPLIT --> KIND{"value mark?"}
    KIND -- "angle brackets" --> REQ["value option, required value"]
    KIND -- "square brackets" --> OPT["value option, optional value"]
    KIND -- "none" --> NEG{"long flag starts<br/>with no?"}
    NEG -- yes --> NOPT["negatable option"]
    NEG -- no --> BOOL["boolean option"]
    REQ --> NAME["the name of the value"]
    OPT --> NAME
    NOPT --> NAME
    BOOL --> NAME
```

## Abstract

Option declaration is how an author adds an option to a [command](../../../terms/command/README.md). The author writes the flags of the option as one short text. Commander reads this text to find the short flag, the long flag, and the kind of the option. It also finds the name under which the program reads the value. Commander rejects flags that it cannot read and flags that the command already uses.

## Introduction

The parse loop needs to know each option before it can find it. For each option, it must know the flags and whether the option takes a value. The author gives all of this in one text, for example "a short p, a long port, and a required value". Thus, the declaration is short, and the help screen can show the same text.

This paper tells how Commander reads that text, and which errors occur at declaration time.

## Related Work

- Parent: [Option Parsing](../README.md) — the parts of option parsing and how they work together.
- The scan that uses these declarations: [Parse Loop](../parse-loop/README.md).
- The default value, preset value, and environment variable of an option: [Value Processing](../value-resolution/value-processing/README.md) and [Source Priority](../value-resolution/source-priority/README.md).
- The mandatory flag and the conflict rule of an option: [Option Checks](../value-resolution/option-checks/README.md).
- The flags text in the help screen: [Help Content](../../help-generation/help-content/README.md).

## Description

**The flags text.** The flags text has one or two flags, and an optional value mark. Commas, spaces, or vertical bars separate the parts. Commander reads the flags in this order:

- A *short flag* is one dash and one character.
- A *long flag* is two dashes and a name.
- The order "long, then short" is also correct.
- Two long flags are also correct. Then the first long flag operates as the short flag. Thus, an author can have a short form with more than one letter.

**The kind of an option.** The value mark and the long flag set the kind. Each option has one kind only.

| Kind | Mark in the flags text | Behavior |
|---|---|---|
| Boolean option | No value mark | It is on or off. It does not take a value. |
| Negatable option | A long flag that starts with "no" | It sets its value to off. |
| Value option, required value | A value name in angle brackets | It always takes a value when it occurs. |
| Value option, optional value | A value name in square brackets | It can occur with or without a value. |

A value option is *variadic* when its value name ends with three dots. A variadic option collects more than one value into a list.

**The name of the value.** The program reads each option value under one name. Commander makes this name from the long flag. It removes the dashes and changes the hyphenated words into one word with capital letters. For a negatable option, it also removes the "no" part. Thus, a negatable option and its positive option share one value. If an option has only a short flag, Commander uses the letter.

```
--dry-run         one value, named from "dry run" as one word
--no-color        the same value as --color
-v                one value, named from the letter "v"
```

**A negatable option without a positive option.** If a negatable option has no positive option with the same name, its value is on by default. Commander sets this default before the first parse, when all options exist.

**Errors at declaration time.** Commander stops with an error in these cases:

1. The flags text has no flag.
2. A short flag has more than one character after the dash.
3. The flags text has too many short flags or too many long flags.
4. A part of the text starts with a dash, but has a different format.
5. A flag of the new option is already a flag of a different option on the same command.

The last error names the flag and the option that already uses it. These errors occur when the program starts, thus an author finds them before a user does.

**More properties on the declaration.** An option declaration can carry more properties. The table shows where each property is used.

| Property | Where it is used |
|---|---|
| Default value, preset value, environment variable | The value layer |
| [Custom parser](../../../terms/custom-parser/README.md), choice list | The value layer |
| Mandatory, conflict rule, implied values | The value layer |
| Hidden, help group | The help screen |

## Conclusion

An option declaration is one short flags text. Commander reads it to find the flags, the kind, and the name of the value. A negatable option shares its value with its positive option. Bad flags and duplicate flags stop the program at declaration time. Next, read the [Parse Loop](../parse-loop/README.md) to see how Commander finds these options on the command line.
