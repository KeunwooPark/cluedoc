---
title: Suggestions
sources:
  - lib/suggestSimilar.js
  - lib/command.js
---

```mermaid
flowchart TD
    W["incorrect word"] --> CAND["collect the visible known names"]
    CAND --> DIST["measure the edit distance to each name"]
    DIST --> KEEP{"distance 3 or less<br/>and similarity more than 40 percent?"}
    KEEP -- no --> NONE["no suggestion"]
    KEEP -- yes --> BEST["keep the names with the smallest distance"]
    BEST --> OUT["add the suggestion to the message"]
```

## Abstract

A suggestion is a possible correct name that Commander adds to an unknown option error or an unknown command error. Commander compares the incorrect word with each visible known name. It keeps only names that are near the word, and it shows the nearest ones. Suggestions are on by default, and an author can turn them off.

## Introduction

Many command line mistakes are spelling mistakes: one letter is missing, extra, or in the wrong place. A message that only says "unknown option" makes the user search the help screen. A message that also says "Did you mean …?" lets the user correct the mistake at once.

A suggestion must not be wrong too often. Thus, Commander uses a strict limit on how different the two words can be. It also uses only names that the help screen shows, so it never suggests a hidden name.

## Related Work

- Parent: [Error Handling](../README.md) — the parts of error handling and how they work together.
- The two errors that can carry a suggestion: [Error Types](../error-types/README.md).
- The visible options and [subcommands](../../../terms/command/subcommand/README.md) that give the known names: [Help Content](../../help-generation/help-content/README.md).
- The rule that limits the options of ancestors: [Positional Rules](../../option-parsing/positional-rules/README.md).

## Description

**The edit distance.** Commander measures the *edit distance* between the incorrect word and each known name. The edit distance counts the smallest number of these changes that make one word into the other:

- The insertion of a letter.
- The deletion of a letter.
- The replacement of a letter.
- The exchange of two adjacent letters.

For an option, Commander compares the names without their two dashes.

**Which names it keeps.** Commander keeps a known name only if both rules are true:

1. The edit distance is 3 or less.
2. The similarity is more than 40 percent. The similarity compares the edit distance with the length of the longer word.

Commander never suggests a name with only one letter. If more than one name has the smallest distance, Commander shows all of them in alphabetical order.

```
error: unknown option '--verbos'
(Did you mean --verbose?)

error: unknown command 'stauts'
(Did you mean status?)
```

**Where the known names come from.** The known names are different for each type of error:

- *Unknown option.* Commander suggests only for long options. It collects the visible long options of the [command](../../../terms/command/README.md) and of its ancestors. It stops before an ancestor that uses positional options.
- *Unknown command.* Commander collects the visible subcommands of the current command. It also collects the first alias of each subcommand.

```mermaid
flowchart LR
    subgraph Option["unknown option"]
      O1["this command"] --> O2["its parent"] --> O3["up to an ancestor<br/>with positional options"]
    end
    subgraph Command["unknown command"]
      C1["visible subcommands"] --> C2["their first aliases"]
    end
```

**Suggestions can be off.** An author can turn off suggestions for a command. Subcommands that the parent makes get a copy of this setting. When suggestions are off, the message has only the error.

## Conclusion

A suggestion is a close match from the visible names. Commander measures the edit distance, keeps only close and similar names, and shows the nearest ones in order. To see the full message and how the program exits after it, read [Exit Control](../exit-control/README.md).
