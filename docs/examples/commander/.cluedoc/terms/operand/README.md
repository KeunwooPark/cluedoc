---
title: Operand
aliases: [command-argument, plain argument]
sources:
  - lib/command.js
---

```
  deploy    --env prod    -v       site-a    site-b
  ───────   ──────────    ──       ──────    ──────
  operand   option and    option   operand   operand
            its value
     │
     └── the first operand names a subcommand, or it fills the first argument slot
```

## Abstract

An operand is a word of the command line that is not an option and not the value of an option.

## Introduction

The word "argument" has three meanings near Commander: every word from the operating system, a declared positional argument, and the value of an option. This makes the term easy to confuse. The papers use "word" for any input word, "operand" for a plain word, and "positional argument" for a declared slot. Commander's own guides call an operand a "command-argument".

## Related Work

- Parent: [Terms](../README.md) — the index of all entries.
- Easy to confuse with: [Subcommand](../command/subcommand/README.md), because the name of a subcommand is an operand until the parent matches it.
- Feature papers that use the term:
  - [Command Model](../../features/command-model/README.md)
  - [Command Declaration](../../features/command-model/command-declaration/README.md)
  - [Dispatch](../../features/command-model/dispatch/README.md)
  - [Error Handling](../../features/error-handling/README.md)
  - [Error Types](../../features/error-handling/error-types/README.md)
  - [Option Parsing](../../features/option-parsing/README.md)
  - [Parse Loop](../../features/option-parsing/parse-loop/README.md)
  - [Positional Rules](../../features/option-parsing/positional-rules/README.md)
  - [Positional Arguments](../../features/positional-arguments/README.md)

## Description

**Where operands come from.** The parse loop puts each word into one of three groups. The table compares them.

| Group | What it holds | What occurs next |
|---|---|---|
| Known option | An option of the current command, with its value | The value layer stores the value. |
| Operand | A plain word, or a word after the double dash | It names a subcommand, or it fills an argument slot. |
| Unknown word | The first unknown option and all words after it | A subcommand parses these words again. |

**Properties.**

- The order of operands is important. Commander uses their position, not a name.
- A negative number is an operand in a command without subcommands.
- After the double dash, every word is an operand, also a word that starts with a dash.

**Difference from a positional argument.** An operand is input from the user. A positional argument is a slot that the author declares. Commander puts each operand into one slot, from left to right.

## Conclusion

An operand is a plain input word, and a positional argument is the declared slot that it fills.
