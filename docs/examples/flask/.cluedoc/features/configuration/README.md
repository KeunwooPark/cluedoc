---
title: Configuration
sources:
  - src/flask/config.py
  - src/flask/app.py
  - src/flask/sansio/app.py
  - src/flask/helpers.py
---

```mermaid
flowchart LR
    BIS["Built-in Settings"] -->|"default values"| CFG[("Configuration store")]
    LS["Load Sources"] -->|"objects, files, environment"| CFG
    IF["Instance Folder"] -. "base for relative files" .-> LS
    CFG --> USE["Flask and your code read settings by name"]
```

## Abstract

The configuration is the one place where an application keeps the values that control its behavior. Examples are the secret key for sessions, the debug flag, the cookie options, and the settings of your own code. Flask gives a configuration store that acts as a dictionary. This feature has three parts. The built-in settings give the default values. The load sources fill the store from objects, files, and the environment. The instance folder holds the local files of one installation.

## Introduction

Most applications have values that change between environments, such as development and production. A change of environment must not cause a change of the program code. Also, secret values must not be in the source code. A configuration system collects these values from their sources. Then it gives them to the code in one form.

Flask uses a simple approach. The configuration store is a dictionary with some load functions, and it has no schema. The framework and your application read settings from the same configuration store by name.

## Related Work

- Parent: [Flask](../../README.md) — This paper gives the overview of the project.
- Child: [Built-in Settings](./built-in-settings/README.md) — This paper lists the settings that Flask reads, and their default values.
- Child: [Load Sources](./load-sources/README.md) — This paper describes how the load functions fill the configuration store.
- Child: [Instance Folder](./instance-folder/README.md) — This paper describes the private folder for the local files of an installation.
- [Sessions and Secure Cookies](../sessions-and-secure-cookies/README.md) — This paper describes the session settings: the secret key, the cookie attributes, and the session lifetime.
- [Application and Request Lifecycle](../application-and-request-lifecycle/README.md) — This paper describes the request pipeline, which reads the debug flag and the error settings.
- [Routing and URL Building](../routing-and-url-building/README.md) — This paper describes how URL building uses the server name outside a request.
- [Blueprints](../blueprints/README.md) — This paper describes blueprints, which all share the one configuration store of the application.

## Description

### One store, read by name

The configuration store belongs to the application object. Flask features read their settings from it, and your view functions read your settings from it. Because there is only one store, there is only one place to change behavior. All blueprints of an application share the store.

Code without a direct reference to the application object reads the configuration through the [context proxy](../../terms/context-proxy/README.md) for the current application. This works in each [context](../../terms/context/README.md), also in the [application context](../../terms/context/application-context/README.md) of a command. You can also get all settings with a common name prefix as a separate dictionary. This is useful when a group of settings goes to one library.

### How the parts work together

The store gets its values in a fixed sequence. Flask makes the store with the built-in settings when it makes the application. Then your code calls the load functions. The instance folder decides where relative file paths start, if you turn on that option.

```mermaid
sequenceDiagram
    participant App as Application
    participant Store as Configuration store
    participant Load as Load functions
    participant Code as Flask and your code
    App->>Store: Make the store with the built-in settings
    Load->>Store: Load from an object
    Load->>Store: Load from a file
    Load->>Store: Load from the environment
    Code->>Store: Read settings by name
```

A later load replaces an earlier value with the same name. Thus the order of the loads is the order of priority.

### The parts

**Built-in Settings.** Flask fills the store with default values for its own settings when it makes the application. Some settings are also attributes of the application object, such as the debug flag and the secret key. See [Built-in Settings](./built-in-settings/README.md).

**Load Sources.** Many load functions fill the same store. Most of them take only names in capital letters. The sources are objects, Python files, data files, environment variables, and key-value pairs. See [Load Sources](./load-sources/README.md).

**Instance Folder.** The instance folder is a private folder for files that belong to one installation, such as a local settings file. If you turn on the option, relative file paths of the configuration start at the instance folder. See [Instance Folder](./instance-folder/README.md).

## Conclusion

The configuration is one dictionary on the application, and you can fill it from objects, files, and the environment. Flask and your code read it in the same way. Start with [Built-in Settings](./built-in-settings/README.md) to see what Flask reads. Then read [Load Sources](./load-sources/README.md) and [Instance Folder](./instance-folder/README.md).
