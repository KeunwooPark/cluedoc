---
title: Help Layout
sources:
  - lib/help.js
  - lib/command.js
---

```mermaid
flowchart TD
    ITEMS["pairs of term and description"] --> MEASURE["find the widest term in all sections"]
    MEASURE --> PAD["add spaces to each term"]
    PAD --> Q{"40 or more columns<br/>for the description?"}
    Q -- yes --> WRAP["wrap the description"]
    Q -- no --> KEEP["do not wrap"]
    WRAP --> COLS["two aligned columns"]
    KEEP --> COLS
    COLS --> STYLE["add style, or remove color codes"]
```

## Abstract

Help layout arranges the help content as text. It puts the terms in one column and the descriptions in a second column. All descriptions start in the same column across all sections. Long descriptions wrap to the width of the terminal. A style layer can add color or emphasis, and the layout stays aligned.

## Introduction

A help screen is easy to read when its columns align. But the terms have different lengths, and the terminal has a limited width. If the text does not wrap, long descriptions break at the edge of the terminal in the middle of words. The layout step solves both problems with a small set of rules.

Color adds a third problem. Color codes are characters in the text, but they do not take space on the screen. The layout must measure only the visible characters.

## Related Work

- Parent: [Help Generation](../README.md) — the parts of help generation and how they work together.
- The items that this step arranges: [Help Content](../help-content/README.md).
- The step that writes the arranged text: [Help Display](../help-display/README.md).
- The output functions that give the width and the color support: [Exit Control](../../error-handling/exit-control/README.md).

## Description

**Measure and pad.** First, the pass finds the widest term in all sections together. Then it adds spaces to each term to make it that width. Two spaces separate the term from its description, and each item has an indent of two spaces. Thus, all descriptions start in the same column.

```
Options:
  -f, --force          skip the checks
  -o, --output <file>  the file for the result. If the file
                       exists, the tool writes over it.

Commands:
  status               show the last deploy
```

**The help width.** The help width is the width of the output. These rules set it:

- If the output is a terminal, the help width is the width of the terminal.
- If the output is not a terminal, the help width is 80 columns.
- The author can set a fixed help width in the help configuration.

The help screen for an error goes to the error stream. Thus, Commander uses the width of the error stream for it.

**Wrap rules.** The pass wraps each description to the space that is left after the term column. It indents the continuation lines to the same column as the description. The description of the [command](../../../terms/command/README.md) itself wraps to the full help width. These rules stop the wrap:

- If less than 40 columns are available for descriptions, the pass does not wrap the text.
- If a description has its own indented lines, the pass does not wrap it. The author has already formatted it.

The pass breaks a line only at a space. It removes the space at the start of the next line.

**Style.** A separate style layer can add color or emphasis to each part of the screen. Each part has its own style function, for example the titles, the option terms, the [subcommand](../../../terms/command/subcommand/README.md) terms, and the descriptions. By default, each style function makes no change. The author replaces the functions that need a style.

```mermaid
flowchart LR
    TXT["plain text"] --> STY["style function"]
    STY --> W["measure only the visible characters"]
    W --> OUT{"output supports color?"}
    OUT -- yes --> KEEP["keep the color codes"]
    OUT -- no --> STRIP["remove the color codes"]
```

**Color and the output.** The pass measures each term without its color codes, thus the columns stay aligned. Before it writes, Commander checks if the output supports color. If not, Commander removes the color codes. The usual color settings in environment variables also apply:

- A "no color" setting turns color off.
- A "force color" setting turns color on, unless its value is zero or false.

## Conclusion

Help layout makes two aligned columns from the terms and descriptions. It pads the terms to the widest term, wraps descriptions to the help width, and stops the wrap when space is too small. A style layer adds color without a change to the alignment. Next, read [Help Display](../help-display/README.md) to see when the screen appears.
