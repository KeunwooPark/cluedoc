---
title: Template Customization
sources:
  - command.go
  - cobra.go
---

```mermaid
flowchart TD
    ROOT["root command:
    replaces the help template"] --> C1["server: sets nothing,
    uses the template of the root"]
    ROOT --> C2["config: replaces it again"]
    C1 --> G1["start: uses the template of the root"]
    C2 --> G2["get: uses the template of config"]
```

## Abstract

Cobra writes its help page, usage text, and version text with *templates*. The author can replace each template, or replace the full function that writes a text. A command uses the replacement of its nearest ancestor that sets one. Thus, the author can change the style of all documentation at the [root command](../../../terms/root-command/README.md), and change it again for one branch. The author can also add new functions that all templates can call.

## Introduction

The default texts suit most programs. But some programs need a different format, for example a company style, a different order of sections, or text in a different language. Some programs must also show data that the default text does not contain.

If the author must change the text on each command, the work is large and the commands differ. Thus, Cobra lets the author make a replacement one time and gives it to the full branch below. The author can change only the format, with a template. The author can also take full control, with a function.

## Related Work

- Parent: [Help & Usage](../README.md) shows how the texts, the entry points, and the generator work together.
- [Help Text](../help-text/README.md) shows the default sections that a replacement changes.
- [Help Command and Flags](../help-command-and-flags/README.md) shows the version flag, which uses the version template.
- [Inherited Settings](../../command-tree/inherited-settings/README.md) shows the same nearest-ancestor rule for streams and other settings.
- [Flag Parsing](../../flag-handling/flag-parsing/README.md) shows where the function that changes flag errors applies.
- [Error Reporting](../../execution-and-dispatch/error-reporting/README.md) shows where the prefix of error messages appears.

## Description

### What the author can replace

The author can replace these items on each command:

| Item | What it changes |
|---|---|
| Usage template | the format of the usage text |
| Usage function | all behavior when the command must show its usage text |
| Help template | the format of the help page |
| Help function | all behavior when the command must show its help page |
| Version template | the format of the version text |
| Error prefix | the word before each error message, by default "Error:" |
| Flag error function | the error that the command returns when the parse of its flags fails |

A template changes only the format. The framework still collects the data, merges the inherited flags, and selects the output stream. A function replaces all of this behavior. Thus, a help function can write to a different place or show a different page.

### The nearest-ancestor rule

When a command needs one of these items, it looks at itself first. If it has no replacement, it looks at its parent, then at the grandparent, up to the root. If no command on the path sets the item, the command uses the default of the framework.

```mermaid
flowchart LR
    T["target command"] -->|"not set"| P["parent"]
    P -->|"not set"| R["root command"]
    R -->|"not set"| D["default of the framework"]
    T -->|"set"| U["use it"]
    P -->|"set"| U
    R -->|"set"| U
```

Thus, a replacement on the root command applies to the full program. A replacement on a middle command applies only to its branch. If the author sets an empty template, the command removes its replacement and uses the rule again.

### Template data and template functions

A template gets the command as its data. Thus, a template can show each property of the command, for example its name, its path, its children, and its flags. The framework also gives each template a set of helper functions. These functions trim spaces, pad a name to a column width, and compare numbers.

The author can add new functions to this set. The new functions apply to all templates in the program, not to one branch. The author must add a function before a template that calls it runs.

### Default output without templates

The defaults of the framework do not parse a template. Each default is a function that writes the same text as the default template. Thus, a program that keeps the defaults does not pay for the parse. When the author sets a template, the framework parses that template each time that it writes the text. If the template text is not correct, the program stops at that point. The author can read the current template of each command, also when the command uses the default.

## Conclusion

Template customization lets the author change the documentation at one place. A template changes the format, and a function changes all behavior. Each command uses the replacement of its nearest ancestor, so the root sets the style of the full program and a branch can change it. Template functions are the one exception, because they apply to the full program. To see the sections that a template writes, read [Help Text](../help-text/README.md).
