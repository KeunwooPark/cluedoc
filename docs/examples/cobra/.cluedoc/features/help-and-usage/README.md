---
title: Help & Usage
sources:
  - command.go
  - cobra.go
  - doc/
---

```mermaid
flowchart LR
    DATA["command data:
    name, descriptions,
    flags, children"] --> TMPL["templates"]
    TMPL --> TEXT["help page,
    usage text,
    version text"]
    TEXT --> TERM["terminal"]
    DATA --> GEN["document generator"]
    GEN --> FILES["document files"]
```

## Abstract

Each command already has a name, descriptions, a list of [flags](../../terms/flag/README.md), and a list of children. Cobra uses this data as the only source of its documentation. Templates change the data into a help page, a usage text, and a version text, which the program shows in the terminal. A help flag, a help command, and a version flag let the user ask for these texts. A separate generator writes the same data into document files. This paper shows these parts and how they work together.

## Introduction

Help text is the place where users learn a tool. But help text takes time to write, and it quickly becomes incorrect. When the author adds a flag or a subcommand, the author must also change the help text, and the author often forgets.

Cobra removes this problem. The command definitions already contain the data that help needs. Thus, the framework makes the text from the definitions each time that it shows the text. The text always agrees with the real structure of the program. The author writes descriptions and examples, and the framework does the rest. The author can also change the format of all text at one place.

## Related Work

- Parent: [Cobra](../../README.md) gives the overview of the framework.
- Child: [Help Text](./help-text/README.md) shows the content of the usage text and the help page, and when the framework shows each one.
- Child: [Help Command and Flags](./help-command-and-flags/README.md) shows how the user asks for help and for the version.
- Child: [Template Customization](./template-customization/README.md) shows how the author changes the format of the text.
- Child: [Document Generation](./document-generation/README.md) shows how the framework writes the tree into document files.
- [Command Tree](../command-tree/README.md) supplies the children, the command groups, and the hidden commands that help lists.
- [Flag Handling](../flag-handling/README.md) supplies the flags of each scope that help lists.
- [Execution & Dispatch](../execution-and-dispatch/README.md) decides when a help request or an error stops the command.

## Description

The documentation has one data source and two outputs. The terminal output comes from templates that the framework fills when the program runs. The file output comes from a generator that the author calls one time, for example in a build step.

```mermaid
flowchart TD
    subgraph ASK ["The user asks"]
    HF["help flag"]
    HC["help command"]
    VF["version flag"]
    end
    subgraph AUTO ["The framework decides"]
    NR["command that is not runnable"]
    ER["error in a command"]
    end
    HF --> HP["help page"]
    HC --> HP
    NR --> HP
    ER --> UT["usage text"]
    VF --> VT["version text"]
    HP -.->|"contains"| UT
```

**The main flow.** When a command must show help, the framework collects the data of that command. It adds the flags that the command gets from its ancestors and the list of its visible children. Then it gives the data to a template, and the template writes the text. The framework does this again each time, so no text is stored.

**Help Text.** The framework makes two texts from the same data. The usage text is a short summary that the framework shows after an error. The help page is the long description of the command, followed by the usage text. [Help Text](./help-text/README.md) describes the sections of these texts, the two lists of flags, and the output stream of each text.

**Help Command and Flags.** The framework adds the entry points that let the user ask for documentation. Each command gets a help flag. The [root command](../../terms/root-command/README.md) gets a help command if it has subcommands. A command with a version gets a version flag. [Help Command and Flags](./help-command-and-flags/README.md) describes these entry points and how an author can replace them.

**Template Customization.** The author can replace the template or the function of each text. The replacement applies to the command and to all commands below it. [Template Customization](./template-customization/README.md) describes what the author can replace and how a command finds the replacement.

**Document Generation.** A separate generator writes one document for each visible command. It can write manual pages, Markdown, reStructuredText, and YAML. [Document Generation](./document-generation/README.md) describes which commands get a document and what each document contains.

## Conclusion

Help and usage in Cobra come from data, not from text that the author writes. Templates make the terminal text, the entry points let the user ask for it, and the generator writes the same data into files. Because all outputs use one source, they agree with the program and with each other. Start with [Help Text](./help-text/README.md) to see what the user reads. Then read [Template Customization](./template-customization/README.md) to change its format.
