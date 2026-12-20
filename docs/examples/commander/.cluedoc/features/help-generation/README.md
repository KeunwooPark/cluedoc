---
title: Help Generation
sources:
  - lib/help.js
  - lib/command.js
---

```mermaid
flowchart LR
    DECL["the declarations<br/>of the command"] --> CONT["Help Content<br/>what the screen lists"]
    CONT --> LAY["Help Layout<br/>columns, wrap, style"]
    LAY --> DISP["Help Display<br/>when, where, exit code"]
    DISP --> SCREEN["the help screen"]
```

## Abstract

Help generation makes the help screen of a [command](../../terms/command/README.md). The author does not write the help screen. Commander makes it from the same declarations that the parse uses. Thus, the help screen always agrees with the program. This paper names the three parts of help generation: the content, the layout, and the display. It also tells how they work together.

## Introduction

A command line tool must be able to tell the user how to use it. Help text that the author writes by hand is difficult to keep correct. If an author adds an option and forgets the help text, the help text becomes incorrect. Commander solves this problem because it makes the help screen from the declarations. When an author adds an option, the help screen shows it immediately.

The reader must think of help as a *rendering pass* over the live declarations. The pass collects items, arranges them as text, and writes the text. An author can change each step, but the default result is a clear, usual help screen.

## Related Work

- Parent: [Commander.js](../../README.md) — help as one of the support capabilities.
- Child: [Help Content](./help-content/README.md) — the usage line and the items that each section lists.
- Child: [Help Layout](./help-layout/README.md) — how the pass aligns, wraps, and styles the text.
- Child: [Help Display](./help-display/README.md) — when the screen appears, where it goes, and how the program exits.
- The declarations that help reads: [Option Declaration](../option-parsing/option-declaration/README.md) and [Positional Arguments](../positional-arguments/README.md).
- The tree that gives the list of [subcommands](../../terms/command/subcommand/README.md): [Command Declaration](../command-model/command-declaration/README.md).
- The help screen as a part of an error: [Exit Control](../error-handling/exit-control/README.md).

## Description

The rendering pass has three parts. Each part has its own settings, and each part has its own paper.

```mermaid
sequenceDiagram
    participant T as trigger
    participant C as command
    participant H as help formatter
    participant O as output
    T->>C: show the help screen
    C->>H: format this command
    H->>H: collect the visible items
    H->>H: align, wrap, and style
    H-->>C: the help text
    C->>O: extra text, the help text, extra text
    C->>C: exit with a code
```

**Help Content.** The screen starts with a usage line, then the description of the command. Then it has sections for arguments, options, global options, and subcommands. The pass collects only visible items, and it changes each item into a *term* and a *description*. The author can hide items, put them into named groups, and sort them. See [Help Content](./help-content/README.md).

**Help Layout.** The pass makes two aligned columns. It finds the widest term in all sections and starts all descriptions in the same column. It wraps long descriptions to the width of the terminal. A style layer can add color without a change to the layout. See [Help Layout](./help-layout/README.md).

**Help Display.** The help screen appears for three triggers: a request from the user, a missing subcommand, and an error with help after errors turned on. Each trigger has its own output stream and exit code. The author can also add text before and after the screen. See [Help Display](./help-display/README.md).

The table shows which part to read for each change that an author wants.

| An author wants to … | Part |
|---|---|
| Hide an option, or put commands into groups | Help Content |
| Change the width or add color | Help Layout |
| Add text after the screen, or change the help option | Help Display |

## Conclusion

Help generation is a rendering pass over the live declarations. The content part selects what to show, the layout part arranges it, and the display part writes it and exits. Thus, the help screen is a result of the declarations, and the author does not maintain it separately. Start with [Help Content](./help-content/README.md) to see what the screen lists.
