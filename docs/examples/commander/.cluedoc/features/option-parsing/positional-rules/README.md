---
title: Positional Rules
sources:
  - lib/command.js
---

```mermaid
flowchart LR
    subgraph Default["default"]
      A1["options can occur<br/>before or after a subcommand"]
    end
    subgraph Positional["positional options"]
      B1["options of a command<br/>come before its subcommand"]
    end
    subgraph Pass["pass-through options"]
      C1["the scan stops<br/>at the first operand"]
    end
    Default -- "turn on" --> Positional
    Positional -- "needed by" --> Pass
```

## Abstract

The positional rules are two optional rules that stop the parse loop early. With *positional options*, the options of a [command](../../../terms/command/README.md) must come before its [subcommand](../../../terms/command/subcommand/README.md). With *pass-through options*, the scan stops at the first [operand](../../../terms/operand/README.md), and the other words go onward without a change. The second rule needs the first rule on the parent.

## Introduction

By default, a parent parses all words that it knows, wherever they are on the command line. Thus, a global option can come after a subcommand name, and the parent still finds it. This is usually what a user expects. But it causes two problems.

First, a subcommand cannot use an option name that its parent also uses, because the parent takes the option first. Second, some programs start a different tool and must give it words without a change. The parent must not parse the options of that tool. The positional rules solve these two problems.

## Related Work

- Parent: [Option Parsing](../README.md) — the parts of option parsing and how they work together.
- The scan that these rules change: [Parse Loop](../parse-loop/README.md).
- The walk that gets the words after the scan stops: [Dispatch](../../command-model/dispatch/README.md).
- The attach step that checks the pass-through rule: [Command Declaration](../../command-model/command-declaration/README.md).
- The limit that positional options put on suggestions for options: [Suggestions](../../error-handling/suggestions/README.md).

## Description

**Positional options.** When this rule is on, the parse loop stops at a subcommand. The stop occurs only before the loop finds the first operand or the first unknown word. Then the loop examines the word:

- If the word names a subcommand, the loop keeps it as the operand. All other words go to the subcommand as unknown words.
- If the word names the help command, the loop keeps it and all other words as operands.
- If the command has a default command, all words from this word go to the default command.

Thus, a word after the subcommand name is never an option of the parent. A subcommand can then use an option name that its parent also uses. Subcommands that the parent makes get a copy of this rule.

```mermaid
sequenceDiagram
    participant P as parent with positional options
    participant S as subcommand
    Note over P: words: --debug build --debug
    P->>P: take the first --debug
    P->>S: "build" names a subcommand, stop
    P->>S: send the other words: --debug
    S->>S: take --debug as its own option
```

**Pass-through options.** When this rule is on, the parse loop stops at the first word that is not a known option. That word and all other words go onward without a change. If the word is an unknown option, the words go to the unknown list. If not, they go to the operand list. The program can then give these words to a different tool.

This rule also includes the stop at a subcommand that positional options make. Thus, a command with pass-through options and subcommands still dispatches correctly.

```
tool --verbose run --flag value
     ^ parent     ^ first operand: the scan stops here
                    "run --flag value" goes onward without a change
```

**The rule between the two.** A subcommand can use pass-through options only if its parent uses positional options. If not, the parent can take an option that the subcommand must pass through. Commander checks this rule in two places:

1. When the author turns on pass-through options on a command that already has a parent.
2. When the author attaches a command with pass-through options to a parent.

In both cases, if the parent does not use positional options, Commander reports an error at declaration time.

**Effect on suggestions.** With positional options, the options of a parent do not apply below the subcommand. Thus, the suggestion for an unknown option stops before an ancestor with positional options. It does not use the options of that ancestor or of the ancestors above it.

## Conclusion

The positional rules make the position of an option important. Positional options stop the parent at its subcommand, thus each level owns its own options. Pass-through options stop the scan at the first operand and keep the other words as they are. A subcommand needs positional options on its parent before it can pass words through. To see the full scan that these rules change, read the [Parse Loop](../parse-loop/README.md).
