---
title: Custom Parser
aliases: [argument parser, parse function, custom processing]
sources:
  - lib/option.js
  - lib/argument.js
  - lib/command.js
---

```mermaid
flowchart LR
    RAW["raw text"] --> CP["custom parser"]
    PREV["previous value"] --> CP
    CP --> VAL["new value"]
    CP -. "rejects the text" .-> ERR["invalid value error"]
    CL["choice list"] -. "is a built-in" .-> CP
```

## Abstract

A custom parser is a function of the author that changes the raw text of an option value or an argument into a different value.

## Introduction

Options and positional arguments both use custom parsers, thus several papers use the term. Readers can confuse it with the parse loop, which is a different thing. The parse loop finds the words. A custom parser changes one value after the parse loop finds it.

## Related Work

- Parent: [Terms](../README.md) — the index of all entries.
- Feature papers that use the term:
  - [Action Lifecycle](../../features/command-model/action-lifecycle/README.md)
  - [Error Handling](../../features/error-handling/README.md)
  - [Error Types](../../features/error-handling/error-types/README.md)
  - [Option Parsing](../../features/option-parsing/README.md)
  - [Option Declaration](../../features/option-parsing/option-declaration/README.md)
  - [Value Sources](../../features/option-parsing/value-resolution/README.md)
  - [Source Priority](../../features/option-parsing/value-resolution/source-priority/README.md)
  - [Value Processing](../../features/option-parsing/value-resolution/value-processing/README.md)
  - [Positional Arguments](../../features/positional-arguments/README.md)

## Description

**Properties.**

- It gets two values: the raw text and the previous value. Thus, it can add to a total or to a list.
- For an option, the previous value is the current value of the option. At first, this is the default value.
- For a variadic argument, each run gets the result of the previous run. The first run gets the default value.
- Commander does not run it on a default value or on an implied value.
- It can reject the text with an invalid value error. Commander then adds the name of the option or argument to the message.

**A choice list is a built-in custom parser.** When an author gives a list of permitted values, Commander makes a custom parser for it. This parser rejects a value that is not in the list. For a variadic option or argument, it also collects the values into a list.

**Difference from the parse loop.** The parse loop reads all words and classifies them. A custom parser reads one value, and it runs only for an option or argument that has one.

## Conclusion

A custom parser changes one raw value into a typed value, and a choice list is one kind of custom parser.
