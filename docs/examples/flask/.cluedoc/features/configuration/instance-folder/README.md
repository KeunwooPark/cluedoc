---
title: Instance Folder
sources:
  - src/flask/sansio/app.py
  - src/flask/sansio/scaffold.py
  - src/flask/app.py
---

```mermaid
flowchart TD
    Q{"Instance path given?"}
    Q -->|"yes, absolute"| USE["Use the given path"]
    Q -->|"yes, relative"| ERR["Error"]
    Q -->|"no"| INST{"Is the application an installed package?"}
    INST -->|"no"| NEXT["Folder named instance, next to the main module or package"]
    INST -->|"yes"| PREFIX["Folder under the installation prefix"]
```

## Abstract

The instance folder is a private folder for the files of one installation of an application. Examples are a local settings file and a database file. Flask finds the instance folder next to the main module or package, or under the installation prefix if the application is an installed package. If you turn on instance-relative configuration, the relative file paths of the configuration start at the instance folder.

## Introduction

The code of an application is the same on each server. But each server has its own local files, such as secret settings and data. These files must not go into source control, and they must not go into the installed package. The instance folder gives them a fixed place outside the code.

## Related Work

- Parent: [Configuration](../README.md) — This paper shows how the instance folder works with the built-in settings and the load sources.
- [Load Sources](../load-sources/README.md) — This paper describes the load functions whose relative paths can start at the instance folder.
- [Object and File Loading](../load-sources/object-and-file-loading/README.md) — This paper describes the load of a local settings file.

## Description

### Where the instance folder is

If you give an instance path when you make the application, Flask uses it. Otherwise, Flask finds the instance folder in this way:

| Application | Instance folder |
|---|---|
| A module or a package that is not installed | A folder with the name "instance", next to the module or the package |
| An installed package | A folder with the name of the application and "instance", in the "var" folder of the installation prefix |

```
Not installed                      Installed package
-----------------------------      ----------------------------------
project folder                     installation prefix
├── main module                    ├── library folder
└── instance                       │   └── package of the application
    └── local settings file        └── var
                                       └── name of the app + "-instance"
                                           └── local settings file
```

Flask does not make the instance folder. If your application writes files to it, make the folder first.

### Instance-relative configuration

By default, the relative file paths of the configuration start at the root path of the application. If you turn on instance-relative configuration, they start at the instance folder. Then a file load with a short name reads a local file of the installation.

```mermaid
flowchart LR
    LOAD["Load a settings file by a short name"] --> OPT{"Instance-relative configuration?"}
    OPT -->|"off"| ROOT["Read it from the folder of the application"]
    OPT -->|"on"| INSTF["Read it from the instance folder"]
```

### Other files in the instance folder

The application object can open a file in the instance folder by its relative name. Use this for local data files, such as a small database file. The path of the instance folder is also available as an attribute of the application.

### Failure cases

The instance folder has these rules for failures:

- If you give an instance path that is not absolute, Flask stops with an error when it makes the application.
- If the instance folder does not exist, a load from it fails like a load of a missing file. Use the silent option if the local file is optional.

## Conclusion

The instance folder keeps local files of one installation apart from the shared code. Turn on instance-relative configuration to load local settings by a short name. Go back to [Configuration](../README.md) for the overview.
