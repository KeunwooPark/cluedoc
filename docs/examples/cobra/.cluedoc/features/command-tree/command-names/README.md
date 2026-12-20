---
title: Command Names
sources:
  - command.go
  - cobra.go
---

```mermaid
flowchart TD
    W["typed word"] --> E{"Is it equal to the name
    or an alias of a child?"}
    E -->|"yes"| HIT["select that child"]
    E -->|"no"| P{"Is prefix matching on?"}
    P -->|"no"| MISS["no match"]
    P -->|"yes"| U{"Does exactly one child
    start with the word?"}
    U -->|"yes"| HIT
    U -->|"no"| MISS
```

## Abstract

Each command has a name, and it can have aliases. When the dispatcher walks the command tree, it compares each command word with the names and aliases of the children. This paper gives the rules of that comparison. It also describes the *display name*, which can change how the program name shows in help.

## Introduction

A user selects a command by a word. That word must point to exactly one child, or the dispatcher selects the wrong command. Some programs also want more freedom. For example, a user can type an abbreviation, or a word in upper case. Cobra gives a strict default and two options that make the comparison less strict. Also, a program can show a name in help that is different from the word that selects it.

## Related Work

- Parent: [Command Tree](../README.md) describes the structure that these names label.
- [Command Visibility and Groups](../command-visibility-and-groups/README.md) shows how help lists the names of the children.
- [Command Lookup](../../execution-and-dispatch/command-lookup/README.md) shows the walk that uses these rules at each level.
- [Command Suggestions](../../execution-and-dispatch/command-suggestions/README.md) shows what occurs when no name matches.
- [Root Command](../../../terms/root-command/README.md) defines the command whose display name is the program name.

## Description

### The name and the aliases

The author writes a usage line for each command. The first word of this line is the name of the command. The author can also give *aliases*, which are other words for the same command. For example, a "remove" command can have the alias "rm". An alias selects the command in the same way as the name. Help shows the name and all aliases in the "Aliases" section.

### The match rules

At each level of the tree, the dispatcher compares the next command word with each child. The rules are as follows:

1. The dispatcher looks for a child whose name or alias is equal to the word. If one child matches, the dispatcher selects it immediately.
2. If no child is equal and *prefix matching* is on, the dispatcher looks for children whose name or alias starts with the word.
3. If exactly one child starts with the word, the dispatcher selects it.
4. If two or more children start with the word, or none does, there is no match.

An equal name always wins over a prefix. Thus, prefix matching never changes the result for a full name.

```mermaid
flowchart LR
    T["typed: se"] --> C1["server: starts with se"]
    T --> C2["set: starts with se"]
    C1 --> R["two matches: no match"]
    C2 --> R
    T2["typed: serv"] --> C3["server: the only match"]
```

### The two program-wide options

Two options make the comparison less strict. Both are off by default. Each option applies to the full program, not to one command.

| Option | Effect when on |
|---|---|
| Case-insensitive matching | The equality check ignores the difference between upper case and lower case letters. |
| Prefix matching | The dispatcher accepts the start of a name or alias, if only one child starts with it. |

The prefix check does not use case-insensitive matching. Thus, a prefix must have the same case as the name. Turn on prefix matching with care. When the author adds a new command later, an abbreviation that worked before can become ambiguous.

### The word that the user typed

When the dispatcher selects a command, the framework records the word that selected it. If the user typed an alias, the command can see that alias. If prefix matching selected the command, the command sees the full name or alias, not the short prefix. A command can use this record to change its behavior for each alias.

### The display name

The author can give a command a *display name*. Help uses the display name in the usage line of the command. The [root command](../../../terms/root-command/README.md) also uses it as the first word of each command path, and the version text uses it as the program name. The display name does not change the match rules. The dispatcher still compares words with the name and the aliases. A display name is useful when the program runs as a plugin of a different program, for example "kubectl myplugin".

```mermaid
flowchart TD
    N["name: myplugin"] --> M["used for the match"]
    DN["display name: kubectl myplugin"] --> H["used in help:
    Usage: kubectl myplugin [flags]"]
```

## Conclusion

A command word selects a child by its name or one of its aliases. By default, the word must be equal to the name, with the same case. The program can turn on case-insensitive matching or prefix matching for the full program. A unique prefix selects a command, but an ambiguous prefix selects nothing. The display name changes only what help shows. To see what occurs when no name matches, read [Command Suggestions](../../execution-and-dispatch/command-suggestions/README.md).
