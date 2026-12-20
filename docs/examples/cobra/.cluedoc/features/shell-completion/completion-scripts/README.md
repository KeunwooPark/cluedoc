---
title: Completion Scripts
sources:
  - completions.go
  - bash_completionsV2.go
  - bash_completions.go
  - zsh_completions.go
  - fish_completions.go
  - powershell_completions.go
---

```mermaid
flowchart TD
    ROOT["app (root command)"] --> COMP["completion"]
    COMP --> B["bash"]
    COMP --> Z["zsh"]
    COMP --> F["fish"]
    COMP --> P["powershell"]
    B --> OUT["each subcommand writes
    the script for its shell"]
    Z --> OUT
    F --> OUT
    P --> OUT
```

## Abstract

A completion script is the small part of shell completion that runs in the shell. The program writes the script itself, one script for each of four shells: bash, zsh, fish, and PowerShell. The user runs the program one time to get the script and installs it. After that, the script sends each completion request to the program.

## Introduction

A user must install something in the shell before shell completion can work. Each shell has its own script language, so each shell needs its own script. If the author writes these scripts by hand, the author must keep four scripts in step with the tool.

Cobra makes the scripts from templates. The scripts do not contain the command tree. They contain only the name of the program and the logic that asks the program for candidates. Thus, the user installs the script one time, and it stays correct when the tool gets new commands or flags.

## Related Work

- Parent: [Shell Completion](../README.md) shows how the script and the engine work together.
- [Completion Engine](../completion-engine/README.md) shows how the program answers the requests that the script sends.
- [Active Help](../completion-engine/active-help/README.md) shows which scripts show the messages for the user.
- [Command Visibility and Groups](../../command-tree/command-visibility-and-groups/README.md) shows hidden commands and command groups, which also apply to the completion command.

## Description

**The completion command.** The framework adds a command with the name "completion" to the [root command](../../../terms/root-command/README.md). This command has one subcommand for each shell. Each subcommand writes the script for its shell to the output stream. The help text of each subcommand tells the user how to load the script in the current session and in all new sessions. The completion command and its subcommands accept no positional arguments.

**When the framework adds it.** The framework adds the completion command before dispatch, with these rules:

- If the author turns off the default completion command, the framework does not add it.
- If the root command already has a child with the name or the alias "completion", the framework does not add its own command.
- If the root command has no other subcommands, the framework adds the command only when the user calls it or completes it. The help command and the hidden request command do not count as other subcommands.

The last rule protects a program that has only a root command. If that program got a new subcommand, it could stop to accept positional arguments.

```mermaid
flowchart TD
    S["before dispatch"] --> Q1{"Is the default command turned off?"}
    Q1 -->|"yes"| NO["no completion command"]
    Q1 -->|"no"| Q2{"Does the author define a completion command?"}
    Q2 -->|"yes"| NO2["use the command of the author"]
    Q2 -->|"no"| Q3{"Does the root command have other subcommands?"}
    Q3 -->|"yes"| ADD["add the completion command"]
    Q3 -->|"no"| Q4{"Does the user call or complete it now?"}
    Q4 -->|"yes"| ADD
    Q4 -->|"no"| NO
```

**Options for the author.** The author can change the completion command with these settings on the root command:

- Turn off the default completion command.
- Hide the completion command. It still operates, but help does not list it.
- Put the completion command in a command group, so that help lists it under that group title.
- Turn off the flag that removes descriptions.
- Turn off descriptions for the full program.

**Descriptions in the script.** Each subcommand has a flag that removes the descriptions from the script. A script without descriptions sends its requests to the second name of the hidden request command. Then the engine gives candidates without descriptions. If the author turns off descriptions for the program, the scripts have no descriptions by default, and the subcommands do not have the flag.

**The four shells.** The four scripts have the same task, but the shells have different features:

| Shell | Descriptions | Active help |
|---|---|---|
| bash | yes | yes |
| zsh | yes | yes |
| fish | yes | no: the script turns it off for its requests |
| PowerShell | yes | no: the script turns it off for its requests |

The bash script needs the bash-completion package of the operating system.

**The older bash generator.** The framework also keeps an older generator for bash. This generator writes a large static script that contains the full command tree. The static script completes command names and flag names by itself. It sends a completion request to the program only for dynamic values, and it asks for candidates without descriptions. It also turns off active help. The completion command uses the newer bash script, which is small. The older generator stays for programs that use custom shell functions in their scripts.

```mermaid
flowchart LR
    subgraph NEW ["newer bash script"]
    N1["small script"] --> N2["asks the program at each TAB"]
    end
    subgraph OLD ["older bash script"]
    O1["large script with the tree"] --> O2["asks the program only for dynamic values"]
    end
```

## Conclusion

The program writes its own completion script for each shell, through the completion command. The scripts are small and do not contain the tree, so the user installs them one time. The framework adds the completion command only when it is safe, and the author can hide it, group it, or turn it off. To see what the program does when the script sends a request, read [Completion Engine](../completion-engine/README.md).
