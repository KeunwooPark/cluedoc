---
title: Environment Loading
sources:
  - src/flask/config.py
---

```mermaid
flowchart TD
    subgraph Prefix ["Prefix loader"]
        V["Each variable, in sorted order"] --> P{"Starts with the prefix?"}
        P -->|"no"| SKIP["Ignore it"]
        P -->|"yes"| R["Remove the prefix"]
        R --> J{"Valid JSON?"}
        J -->|"yes"| T["Typed value"]
        J -->|"no"| STR["String value"]
        T --> N{"Double underscore in the name?"}
        STR --> N
        N -->|"yes"| NEST["Set a key in a nested dictionary"]
        N -->|"no"| TOP["Set a top-level setting"]
    end
    subgraph File ["File loader"]
        FV["One variable with a file path"] --> PY["Load the Python file"]
    end
```

## Abstract

Environment loading fills the configuration store from the environment of the process. It has two load functions. The prefix loader reads all variables that start with a prefix, and it parses each value as JSON. The file loader reads one variable that contains the path of a Python settings file, and then it loads that file.

## Introduction

Deployment platforms usually give settings to an application through environment variables. This is also the safest place for secret values, because they are never in source control. But an environment variable is always a string. Environment loading changes these strings into settings of the correct type.

## Related Work

- Parent: [Load Sources](../README.md) — This paper gives the rules and the order that all load functions share.
- [Object and File Loading](../object-and-file-loading/README.md) — This paper describes the load of a Python file, which the file loader uses.
- [Built-in Settings](../../built-in-settings/README.md) — This paper lists the debug flag, which Flask also reads from the environment.

## Description

### The prefix loader

The prefix loader reads all variables that start with a prefix and an underscore. The default prefix is "FLASK". The loader works in these steps for each variable:

1. It removes the prefix from the name.
2. It tries to parse the value as JSON. If the parse fails, the value stays a string.
3. If the name contains a double underscore, it sets a key in a nested dictionary.
4. Otherwise, it sets a top-level setting.

The loader reads the variables in sorted order. It takes all names with the prefix, also names that are not in capital letters. You can give a different parse function in place of JSON.

| Value of the variable | Value in the store |
|---|---|
| A number, such as 8000 | A number |
| The word true or false | A boolean value |
| A JSON list or a JSON object | A list or a dictionary |
| Other text, such as a host name | The same text, as a string |

### Nested dictionaries

A double underscore in a name separates the levels of a nested dictionary. If a level does not exist, the loader makes an empty dictionary for it. Thus you can set one key of a nested setting without a change to the other keys.

```mermaid
flowchart LR
    NAME["Name: database, double underscore, host"] --> L1["Setting: database"]
    L1 --> L2["Key in it: host"]
    L2 --> VAL["Value from the variable"]
```

### The file loader

The file loader reads one variable that contains the path of a Python settings file. Then it loads that file in the same way as a load from a Python file. This lets each server point to its own settings file without a change to the code.

### Failure cases

Environment loading has these rules for failures:

- The prefix loader never fails for a bad value. A value that is not valid JSON stays a string.
- If the variable of the file loader is not set, Flask raises an error. With the silent option, Flask ignores the missing variable.
- If the file that the variable names does not exist, the rules of a load from a Python file apply.

## Conclusion

Use the prefix loader for secret values and for values that change for each deployment. The loader gives each value the correct type, and it can set keys in nested settings. Load from the environment last, so that it replaces the values from code and files. Go back to [Load Sources](../README.md) for the order of the loads.
