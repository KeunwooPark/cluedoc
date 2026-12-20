---
title: Object and File Loading
sources:
  - src/flask/config.py
---

```mermaid
flowchart LR
    OBJ["Class or module"] -->|"capital attributes"| STORE[("Configuration store")]
    NAME["Import name"] -->|"import, then capital attributes"| STORE
    PY["Python file"] -->|"run, then capital names"| STORE
    DATA["Data file"] -->|"parse function, then capital keys"| STORE
    MAP["Key-value pairs"] -->|"capital keys"| STORE
```

## Abstract

Object and file loading fills the configuration store from sources that you control. You can load the attributes of a class or a module, the names of a Python file, or the keys of a data file. You can also load a set of key-value pairs. Each of these loads takes only names in capital letters. A file load can ignore a file that does not exist.

## Introduction

Most applications keep their base settings in code or in a file next to the code. Classes are a good fit for profiles, such as one class for development and one for production. Files are a good fit for the settings of one server. These load functions read all of these forms.

## Related Work

- Parent: [Load Sources](../README.md) — This paper gives the rules and the order that all load functions share.
- [Environment Loading](../environment-loading/README.md) — This paper describes the other group of load functions.
- [Instance Folder](../../instance-folder/README.md) — This paper describes the folder where a local settings file usually lives.
- [Built-in Settings](../../built-in-settings/README.md) — This paper lists the settings that a load usually replaces.

## Description

### Load from an object

You can keep settings as attributes of a class or a module and load them together. Flask takes only the attributes with capital-letter names. You can give the object itself or its import name. If you give an import name, Flask imports the object first.

With classes, you can define a base profile and a subclass for each environment. The subclass gets the attributes of the base class. If a class uses computed properties, make an instance of the class before you load it. A plain dictionary does not work with this load, because its keys are not attributes.

```mermaid
flowchart TD
    B["Base profile: shared settings"] --> D["Development profile"]
    B --> P["Production profile"]
    D -->|"load"| S[("Store")]
```

### Load from a Python file

Flask runs a Python file and takes its capital-letter names. The result is the same as a load from a module. The file can have any extension. Because Flask runs the file, put only trusted files in this load.

### Load from a data file

Settings can also come from a data file, such as a JSON file or a TOML file. You give the parse function for the file format. The parse function reads the open file and returns a mapping. You can tell Flask to open the file in binary mode, because some parse functions need bytes. Then Flask takes the capital-letter keys of the mapping.

### Load from key-value pairs

You can give a mapping or a set of named values directly. Flask takes the capital-letter keys and ignores the others. This load is useful in tests and in a function that makes the application.

### Failure cases

The loads have these rules for failures:

| Situation | Result without the silent option | Result with the silent option |
|---|---|---|
| The file does not exist | Error | Flask ignores the file |
| The path is a folder | Error | Flask ignores the path |
| Another read error | Error | Error |
| The import name does not exist | Error | No silent option for this load |

The error message for a file tells you that Flask cannot load the configuration file. Errors in the content of a file, such as bad syntax, always stop the load.

## Conclusion

Use objects for profiles and files for the settings of one server. All of these loads take only capital-letter names. Use the silent option only for a file that is optional. Read [Environment Loading](../environment-loading/README.md) to add secret values from the environment.
