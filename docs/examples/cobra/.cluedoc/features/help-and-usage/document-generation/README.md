---
title: Document Generation
sources:
  - doc/man_docs.go
  - doc/md_docs.go
  - doc/rest_docs.go
  - doc/yaml_docs.go
  - doc/util.go
---

```mermaid
flowchart LR
    T["command tree"] --> GEN["document generator"]
    GEN --> M["manual pages"]
    GEN --> MD["Markdown"]
    GEN --> RS["reStructuredText"]
    GEN --> Y["YAML"]
```

## Abstract

The document generator writes the data of the command tree into document files. It can write manual pages, Markdown, reStructuredText, and YAML. It writes one document for each visible command, and each document links to the parent and to the visible children of its command. The author calls the generator from a separate step, for example a build step. Thus, the reference documents of a program come from the same data as its help page.

## Introduction

A help page helps a user who already has the program. But many users read about a tool before they install it, for example on a website or in the manual system of the operating system. If the author writes these documents by hand, they soon disagree with the program.

The document generator solves this problem. It walks the same tree that the program uses, and it writes a document for each command. The author runs it again after each change, and the documents agree with the program. The generator is a separate part of Cobra. A program that does not use it does not include it.

## Related Work

- Parent: [Help & Usage](../README.md) shows how the texts, the entry points, and the generator work together.
- [Help Text](../help-text/README.md) shows the help page, which contains the same data as each document.
- [Help Command and Flags](../help-command-and-flags/README.md) shows the help command and the help flag, which the generator adds before it writes.
- [Command Visibility and Groups](../../command-tree/command-visibility-and-groups/README.md) shows which commands are hidden or deprecated, and thus get no document.
- [Flag Scopes](../../flag-handling/flag-scopes/README.md) shows the two lists of flags that each document contains.

## Description

### Which commands get a document

The author gives the generator a start command and a target folder. The generator writes a document for the start command. Then it goes down the tree and writes a document for each child that is visible. The generator skips these children and all commands below them:

- a hidden command
- a deprecated command
- the help command
- a command that is not runnable and has no visible children, for example a help topic

```mermaid
flowchart TD
    R["app: document"] --> S["server: document"]
    R --> H["help: skipped"]
    R --> X["secret (hidden): skipped"]
    R --> TOP["topics (help topic): skipped"]
    S --> ST["start: document"]
    X --> XC["child of secret: skipped"]
```

The name of each file comes from the path of the command. For Markdown, reStructuredText, and YAML, an underscore replaces each space in the path. For manual pages, a dash replaces each space by default, and the manual section is the file extension. The author can select a different separator for manual pages. Thus, two different paths can give the same file name when command names contain dashes. The author can also write the document of one command to a stream, without the tree.

### What each document contains

Before the generator writes a document, it adds the help command and the help flag to the command. Thus, the documents show the same entry points as the program. Each document contains the data in the table that follows, if the command has that data.

| Part | Content |
|---|---|
| Name and synopsis | the path and the short description |
| Description | the long description |
| Usage line | only if the command is runnable |
| Examples | the examples from the author |
| Options | the flags that the command declares |
| Inherited options | the [inherited flags](../../../terms/flag/persistent-flag/inherited-flag/README.md) |
| See also | the parent, and the visible children sorted by name |

A manual page always has a synopsis with the usage line, also for a command that is not runnable. If the command has no long description, a manual page and a reStructuredText document use the short description. Hidden flags and deprecated flags do not show, except in YAML, which lists all flags.

### The four formats

```mermaid
flowchart TD
    subgraph FMT ["Formats"]
    MAN["manual page: header with title,
    section, date, source, and manual"]
    MD["Markdown: links between files"]
    RST["reStructuredText: links between files"]
    YML["YAML: structured fields, no links"]
    end
```

- **Manual pages.** The author can give a header with a title, a section, a date, a source, and a manual name. The defaults are the command path in upper case, section one, and the current date. An environment variable for reproducible builds can set a fixed date.
- **Markdown and reStructuredText.** Each document links to the documents of its parent and its children. The author can give a function that changes each link, and a function that adds text to the start of each file.
- **YAML.** Each document is a set of named fields. The "see also" field gives the paths and the short descriptions, not links.

### The generator tag

The generator adds a tag that tells that Cobra made the document, with the date. In Markdown and reStructuredText, the tag is the last line. In a manual page, the tag is in a history section and in the source of the header. YAML documents have no tag.

The author can turn off the tag on a command. If an ancestor turns it off, the generator also turns it off for the commands below. The generator applies this rule only when a document has a "see also" part, which is true for each command below the root.

## Conclusion

The document generator gives a program reference documents in four formats from the same tree as its help. It writes one document for each visible command and skips hidden, deprecated, and help-only commands. Each document lists the declared and inherited flags and links to its neighbors in the tree. To see the help page that contains the same data, read [Help Text](../help-text/README.md).
