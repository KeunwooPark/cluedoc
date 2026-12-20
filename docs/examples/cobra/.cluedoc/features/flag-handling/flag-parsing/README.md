---
title: Flag Parsing
sources:
  - command.go
---

```mermaid
flowchart LR
    W["words for the target command:
    --port 80 -v extra"] --> P["parser
    (merged flag set)"]
    P --> F["flag values:
    port = 80, v = true"]
    P --> A["positional arguments:
    extra"]
    P -->|"parse error"| E["flag error function"]
```

## Abstract

Flag parsing changes the words for a command into flag values and positional arguments. When the [target command](../../../terms/target-command/README.md) starts, it gives its words to the parser with its merged flag set. The parser takes out each known [flag](../../../terms/flag/README.md) and its value. The words that remain are the positional arguments. A command can change the parse in four ways, and this paper describes them.

## Introduction

The words that dispatch gives to a command are mixed. Flags, flag values, and positional arguments can occur in any order. The main action needs them apart: flag values in the flags, and positional arguments as a list. Most commands use the default parse. But some commands need a different behavior. For example, a command that wraps a different program must give all words to that program without a change.

## Related Work

- Parent: [Flag Handling](../README.md) shows how scopes, parsing, and constraints work together.
- [Flag Scopes](../flag-scopes/README.md) shows how the command makes the merged flag set that the parser uses.
- [Flag Constraints](../flag-constraints/README.md) shows the checks on the parse result.
- [Command Lookup](../../execution-and-dispatch/command-lookup/README.md) shows how the dispatcher skips flags before the parse, and how the traverse children strategy parses the flags of each level.
- [Error Reporting](../../execution-and-dispatch/error-reporting/README.md) shows how the framework shows a parse error to the user.
- [Help Command and Flags](../../help-and-usage/help-command-and-flags/README.md) shows the help flag and the version flag, which the framework adds just before the parse.
- [Argument Validation](../../argument-validation/README.md) shows the check of the positional arguments after the parse.

## Description

**The default parse.** Before the parse, the framework adds the help flag to the command. If the command has a version, the framework also adds the version flag. Then it merges the flags of the command, as [Flag Scopes](../flag-scopes/README.md) describes. The parser reads the words from left to right with these rules:

- A flag can use its full name with two dashes, or its short name of one letter with one dash.
- A flag that needs a value takes the next word, or the text after an equals sign.
- A true-or-false switch needs no value.
- A double dash stops the parse, and all words after it are positional arguments.
- An unknown flag is an error.

```mermaid
flowchart TD
    A["next word"] --> Q1{"Is it a double dash?"}
    Q1 -->|"yes"| R["all later words are positional arguments"]
    Q1 -->|"no"| Q2{"Does it start with a dash?"}
    Q2 -->|"no"| POS["positional argument"]
    Q2 -->|"yes"| Q3{"Is the flag known?"}
    Q3 -->|"no"| ERR["parse error"]
    Q3 -->|"yes"| VAL["set the flag value"]
```

**Turn off the parse.** A command can turn off flag parsing. Then the parser does nothing, and all words go to the command as positional arguments, flags included. The framework also does not check the required flags and the flag groups of this command. This setting is for a command that wraps a different program.

**Ignore unknown flags.** A command can tell the parser to ignore unknown flags. Then the parser does not return an error for a flag that is not in the merged flag set. This setting applies to the command that sets it, and not to its children.

**Change the parse error.** A command can set a *flag error function*. If the parse fails, the framework gives the error to this function, and the function returns the error that the user sees. For example, the function can add the usage text to the message. A command without its own function uses the function of its nearest ancestor. If no command in the path sets a function, the framework uses the error from the parser without a change.

```mermaid
flowchart LR
    ERR["parse error on start"] --> Q{"Does start set a flag error function?"}
    Q -->|"yes"| F1["use the function of start"]
    Q -->|"no"| Q2["look at server, then at root"]
    Q2 -->|"one sets it"| F2["use that function"]
    Q2 -->|"none sets it"| F3["use the error without a change"]
```

**Deprecated flags.** The author can mark a flag as deprecated, with a message. If the user sets a deprecated flag, the parse continues, and the flag gets its value. After a parse without an error, the framework shows the warning with the message. The warning goes to the output stream if the author sets one, and to the error stream if not.

## Conclusion

The parser uses the merged flag set to take the flags and their values out of the words. The other words become the positional arguments. A command can turn off the parse, ignore unknown flags, or change the parse error. A deprecated flag still works, but the user sees a warning. To see the checks on the parse result, read [Flag Constraints](../flag-constraints/README.md).
