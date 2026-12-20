---
title: Help Content
sources:
  - lib/help.js
  - lib/command.js
---

```
Usage: tool deploy|d [options] [command] <target>   ← usage line

Deploy the build to a target.                       ← description

Arguments:                                          ← arguments section
  target       the environment (choices: "staging", "prod")

Options:                                            ← options section
  -f, --force  skip the checks (default: false)
  -h, --help   display help for command

Commands:                                           ← commands section
  status       show the last deploy
```

## Abstract

Help content is what the help screen of a [command](../../../terms/command/README.md) lists. The screen has a usage line, a description, and sections for arguments, options, global options, and [subcommands](../../../terms/command/subcommand/README.md). The pass collects only the visible items. It changes each item into a *term*, which tells how to write it, and a *description*, which tells what it does. The author can hide items, put them into groups, and sort them.

## Introduction

A help screen must show the full form of a command and each part that a user can type. It must not show internal items that the user does not need. Commander reads the live declarations and decides, for each item, if it shows and what text it gets.

This paper describes these decisions. The arrangement of the text in columns is a different step.

## Related Work

- Parent: [Help Generation](../README.md) — the parts of help generation and how they work together.
- The next step, which arranges the terms and descriptions: [Help Layout](../help-layout/README.md).
- The triggers that show this content: [Help Display](../help-display/README.md).
- The flags text that becomes the term of an option: [Option Declaration](../../option-parsing/option-declaration/README.md).
- The argument slots in the usage line: [Positional Arguments](../../positional-arguments/README.md).
- The default value and the environment variable that the description of an option shows: [Source Priority](../../option-parsing/value-resolution/source-priority/README.md).

## Description

**The usage line.** The first line of the screen is a summary of the full command line. It has these parts, in order:

1. The names of the ancestors and the name of the command, plus its first alias.
2. A mark for options, if the command has options or the help option.
3. A mark for subcommands, if the command has subcommands.
4. The declared arguments in order, with angle brackets for required slots and square brackets for optional slots.

Thus, the reader sees the full form of the command before the details. An author can replace the usage text after the command name.

**The visible items.** The pass collects the visible items of each section:

- *Arguments.* This section shows only if at least one argument has a description.
- *Options.* The options of the command, plus the built-in help option.
- *Global options.* The options of all ancestors. This section shows only if the author turns it on.
- *Commands.* The subcommands, plus the built-in help command if the command has one.

The pass does not show items that the author marks as hidden. A hidden item still operates.

**The built-in help option and help command.** If an option of the author uses a flag of the help option, the help option does not show that flag. If the author uses both flags, the help option does not show. By default, a command has the built-in help command when it has subcommands but no [action handler](../../../terms/action-handler/README.md). A subcommand of the author with the name "help" also stops it. The author can turn the help command on or off.

**Terms and descriptions.** The pass changes each visible item into two text values. The table shows the two values for each kind of item.

| Item | Term | Description |
|---|---|---|
| Argument | The name of the argument | Its description, then its choice list and default value |
| Option | The flags text | Its description, then its choices, default, preset, and environment variable |
| Subcommand | Its name, first alias, an options mark, and its arguments | Its short summary, or its full description if there is no summary |

The extra data goes in parentheses after the description. An option shows its default value only if the option takes a value, or if the default is on or off. It shows a preset value only if it has an optional value. An author can give a text that replaces the default value in the screen.

**Groups and sort order.** An author can put options or subcommands into named groups. Each group shows under its own heading, in the order that the groups first occur. A command can also set a default heading for the options or subcommands that the author adds to it later. Items without a group show under the usual headings. The author can sort the items in a section by name, or keep the order of the declarations. Options sort by their short flag if they have one.

## Conclusion

Help content is the set of visible items, each as a term and a description, under a usage line. The help option and the help command appear by default and step aside when the author uses their names. Groups and sort order change the arrangement but not the items. Next, read [Help Layout](../help-layout/README.md) to see how the pass arranges these items in columns.
