---
title: Load Sources
sources:
  - src/flask/config.py
---

```mermaid
flowchart TD
    subgraph OF ["Object and File Loading"]
        S1["Object or importable class"]
        S2["Python file"]
        S3["Data file with a parse function"]
        S6["Key-value pairs"]
    end
    subgraph EL ["Environment Loading"]
        S4["Environment variables with a prefix"]
        S5["Environment variable with a file path"]
    end
    S1 -->|"capital names only"| STORE[("Configuration store")]
    S2 -->|"capital names only"| STORE
    S3 -->|"capital names only"| STORE
    S6 -->|"capital names only"| STORE
    S4 -->|"all names with the prefix"| STORE
    S5 -->|"loads the Python file"| STORE
```

## Abstract

The load sources are the functions that fill the configuration store. They have two groups. Object and file loading takes settings from code and files that you control. Environment loading takes settings from the environment of the process. All load functions write into the same store, and a later load replaces an earlier value with the same name.

## Introduction

Settings come from different places in different environments. A base profile lives in the code. A local settings file lives on one server. Secret values come from the environment, so that they are never in source control. The load functions let you combine these places in one store, in the order that you choose.

## Related Work

- Parent: [Configuration](../README.md) — This paper shows how the load sources work with the built-in settings and the instance folder.
- Child: [Object and File Loading](./object-and-file-loading/README.md) — This paper describes the loads from objects, Python files, data files, and key-value pairs.
- Child: [Environment Loading](./environment-loading/README.md) — This paper describes the loads from environment variables.
- [Built-in Settings](../built-in-settings/README.md) — This paper lists the default values that the loads replace.
- [Instance Folder](../instance-folder/README.md) — This paper describes the folder where relative file paths can start.

## Description

### Rules for all load functions

All load functions share these rules:

- Each load writes into the same configuration store.
- Most load functions take only names in capital letters. Thus a source can contain helper values that Flask ignores. The prefix loader for environment variables is different, because it takes all variables with the prefix.
- A relative file path starts at the root path of the configuration. The root path is the folder of the application, or the instance folder if you turn on that option.

### Order and override

If two sources have the same name, the value from the later load replaces the earlier value. A typical order is the default values, then a base object, then a file, and then environment variables. Secret values come last, from the environment.

```mermaid
flowchart LR
    BASE["Default values"] --> L1["Load from an object"] --> L2["Load from a file"] --> L3["Load from the environment"] --> FINAL["Settings in use"]
```

A load does not remove values that it does not contain. Thus each load adds to the result of the loads before it.

### The parts

**Object and File Loading.** These load functions read settings from a class or a module, from a file, or from a set of key-value pairs. The file can be a Python file or a data file, such as JSON or TOML. A file load can ignore a file that does not exist. See [Object and File Loading](./object-and-file-loading/README.md).

**Environment Loading.** The prefix loader reads all variables with a prefix and parses each value as JSON. The file loader reads one variable that contains the path of a settings file. See [Environment Loading](./environment-loading/README.md).

## Conclusion

The load functions fill one store, and the order of the loads decides the priority. Put the defaults first and the secret values last. Read [Object and File Loading](./object-and-file-loading/README.md) for the sources in your code, and [Environment Loading](./environment-loading/README.md) for the sources in the environment.
