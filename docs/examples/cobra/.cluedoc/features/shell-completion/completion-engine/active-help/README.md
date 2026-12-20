---
title: Active Help
sources:
  - active_help.go
  - completions.go
  - bash_completionsV2.go
  - zsh_completions.go
---

```
$ app server start --region <TAB>
Select the region of the new server     <- active help message
--                                      <- separator
eu-west    us-east    us-west           <- candidates
```

## Abstract

Active help is a set of short messages that the shell shows below the candidates while the user types. A completion function of the author adds these messages next to its candidates. The completion engine sends them to the script with a special mark, and the script shows them as text, not as candidates. The user can turn off active help for one program or for all programs.

## Introduction

Candidates tell the user what to type, but not why. Sometimes the user needs a hint, for example "this command needs one more argument" or "no servers exist yet". Help text gives this information, but the user must stop and ask for it.

Active help puts the hint where the user already looks: in the completion output. The author decides which messages to show and when, because only the program knows the context. The framework carries the messages from the program to the shell.

## Related Work

- Parent: [Completion Engine](../README.md) shows the full flow of one completion request.
- [Candidate Selection](../candidate-selection/README.md) shows the completion functions that add the messages.
- [Completion Scripts](../../completion-scripts/README.md) shows which shells show active help.
- [Help Text](../../../help-and-usage/help-text/README.md) shows the full documentation that the user asks for.

## Description

**How a message gets to the shell.** A completion function adds each message to its list of candidates, with a special mark at the start. The function can add many messages, before or after its candidates. The engine writes the messages with the candidates, in the same output. The script finds the mark, removes these lines from the candidates, and shows them as text.

```mermaid
sequenceDiagram
    participant F as completion function
    participant E as completion engine
    participant S as completion script
    participant U as user
    F->>E: candidates + marked messages
    E->>S: all lines, then the directive
    S->>S: separate the marked lines
    S-->>U: messages, a separator, then the candidates
```

**How the shells show it.** Only the bash script and the zsh script show active help:

- In bash, the script shows the messages at the second push of the tab key, above the candidates. If there are no candidates, it shows the typed line again below the messages.
- In zsh, the script shows the messages first. If candidates or file names follow, it adds a separator before them.
- The fish script, the PowerShell script, and the older bash script turn off active help for their requests.

**How the user turns it off.** The user controls active help with two environment variables:

- The variable for one program has the name of the [root command](../../../../terms/root-command/README.md) in upper case, with a fixed suffix.
- The global variable applies to all programs that use the framework.

If the user sets the global variable to zero, the engine removes all messages for all programs. Then the program sees zero as its own value too. If the user sets the variable of one program to zero, the engine removes all messages of that program.

```mermaid
flowchart TD
    G{"Is the global variable zero?"}
    G -->|"yes"| OFF["value is zero: the engine removes all messages"]
    G -->|"no"| P{"value of the program variable"}
    P -->|"zero"| OFF
    P -->|"empty"| ON["messages show"]
    P -->|"other value"| LVL["the program reads the value
    and selects its messages"]
```

**Levels of active help.** The framework gives the value of the program variable to the completion function. The author can define other values than zero, for example a level of detail. The framework does not check these values. If the user sets no variable, the value is empty, and the program shows its default messages.

## Conclusion

Active help adds short hints to the completion output. The completion function of the author adds the messages, the engine sends them with a mark, and the bash and zsh scripts show them above the candidates. The user can turn them off with a variable for one program or for all programs. To see where completion functions get called, read [Candidate Selection](../candidate-selection/README.md).
