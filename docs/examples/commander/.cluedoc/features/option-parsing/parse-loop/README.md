---
title: Parse Loop
sources:
  - lib/command.js
---

```mermaid
flowchart TD
    START["next word"] --> LIT{"is it the<br/>double-dash terminator?"}
    LIT -- yes --> STOP["all other words go to the current list"]
    LIT -- no --> VAR{"a variadic option<br/>collects values?"}
    VAR -- yes --> EAT["send the word as one more value"]
    VAR -- no --> FORM{"long, short, bundled,<br/>or equals form?"}
    FORM -- "known option" --> EMIT["send an option event with the value"]
    FORM -- "not known" --> OPER["keep as an operand or an unknown word"]
    EMIT --> START
    EAT --> START
    OPER --> START
```

## Abstract

The parse loop is one scan from left to right over the words that a [command](../../../terms/command/README.md) gets. It finds the options that the command knows and takes their values. It sends one event for each option that it finds. It writes each other word to one of two lists: the [operands](../../../terms/operand/README.md) or the unknown words. Each level of the command tree runs the parse loop one time.

## Introduction

The same option can have different forms on the command line. It can be a long name or a short letter. It can also be a group of short letters after one dash, or a name with an equals sign and a value. The parse loop must sort all of these words in one scan. At this time, it does not know which command will run.

The parse loop does not validate the words, and it does not calculate values. A word that the current command does not know is not an error yet, because a [subcommand](../../../terms/command/subcommand/README.md) can know it. The value layer later changes each event into a final value.

## Related Work

- Parent: [Option Parsing](../README.md) — the parts of option parsing and how they work together.
- The declarations that tell the loop which options exist: [Option Declaration](../option-declaration/README.md).
- Two rules that stop the loop early: [Positional Rules](../positional-rules/README.md).
- What occurs to each option event: [Value Sources](../value-resolution/README.md).
- What occurs to the operands and the unknown words: [Dispatch](../../command-model/dispatch/README.md).
- The messages for a missing option value and an unknown option: [Error Types](../../error-handling/error-types/README.md).

## Description

**An option can have many forms.** The parse loop knows each form in the list below.

```
--verbose            long boolean option
--output file.txt    long option, value in the next word
--output=file.txt    long option, value after an equals sign
-o file.txt          short option, value in the next word
-abc                 bundled short options: -a, then -b, then -c
-ofile.txt           short option, value in the same word
--no-color           negatable option
```

The equals form applies only to an option that takes a value.

**Bundles of short options.** The parse loop reads a bundle one letter at a time. It applies these rules to the first letter:

- If the letter is a known boolean option, the loop uses it. Then it reads the other letters as a new bundle.
- If the letter is a short option with a required value, the other letters are its value.
- If the letter is a short option with an optional value, the other letters are also its value. An author can turn off this rule. Then the letter operates as a boolean option in the bundle.

**How a value option gets its value.** The two types of value option use different rules:

- An option with a *required value* always takes the next word. This is true also when the next word starts with a dash. If no word is available, the parse loop reports an error.
- An option with an *optional value* takes the next word only if the word does not look like an option. A negative number counts as a value.

A *variadic* option stays active after its first value. It takes each next word as one more value. It stops at the next word that looks like an option, but a negative number counts as a value.

**The scan, step by step.** The parse loop keeps two lists and two temporary states. The lists are the operand list and the unknown list. The states are the active variadic option and the rest of a bundle of short options.

```mermaid
flowchart TD
    A["read the word"] --> B{"double dash?"}
    B -- yes --> Z["copy the other words to the current list, stop"]
    B -- no --> C{"an active<br/>variadic option?"}
    C -- yes --> C2["send as one more value"]
    C -- no --> D{"looks like an option?"}
    D -- yes --> E{"known to this command?"}
    E -- yes --> F["take the value if necessary, send the event"]
    E -- no --> G["this word and all next words go to the unknown list"]
    D -- no --> H{"a positional rule<br/>stops the scan?"}
    H -- yes --> I["send the other words onward, stop"]
    H -- no --> J["keep as an operand"]
```

**Special words.** These rules apply to special words:

- A double dash alone stops the parse loop. All words after it go to the current list, also when they start with a dash. Usually this list is the operand list.
- A word in the form of a negative number is a value, not an option. But if the command or an ancestor has a digit as a short option, this rule does not apply.
- If the current command does not know a word that starts with a dash, the loop changes to the unknown list. That word and all next words go to this list. A subcommand can then find its own options in this list.
- In a command without subcommands, a negative number is an operand, not an unknown word.

**The result.** At the end, the parse loop gives two lists to the command. The operands select a subcommand or fill the argument slots. The unknown words go to the selected subcommand, which parses them again. If no subcommand takes them, the first unknown word becomes an unknown option error. The author can permit unknown options. Then the unknown words join the operands for the argument slots.

## Conclusion

The parse loop is one scan that classifies each word. It reads long, short, bundled, and equals forms. It stops at the double dash, keeps negative numbers as values, and sends unknown words to a subcommand. It sends events for known options, but it does not calculate their values. Follow those events into [Value Sources](../value-resolution/README.md).
