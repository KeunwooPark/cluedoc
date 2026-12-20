---
title: Context Proxy
aliases: [proxy, context local]
sources:
  - src/flask/globals.py
---

```mermaid
flowchart LR
    CODE["Your code"] -->|"uses"| P["Context proxy"]
    P -->|"finds"| VAR["Active context of the current task"]
    VAR -->|"gives"| OBJ["Matching object"]
    P -.->|"no active context"| ERR["Error"]
```

## Abstract

A context proxy looks like a global value, but it forwards each use to the matching object in the active [context](../context/README.md) of the task.

## Introduction

Flask code reads "the current request" or "the current application" without a parameter. This is possible because of the context proxies. A reader must know that these objects are not real global values. Some people say "proxy" or use the old name "context local".

## Related Work

- Parent: [Terms](../README.md) — This index lists all terms.
- [Context](../context/README.md) — This entry describes the object that a context proxy reads from.
- [Proxy Lookup](../../features/the-context-system/proxy-lookup/README.md) — This paper describes how each context proxy finds the active context of the current task.
- [Context Copy and Streaming](../../features/the-context-system/context-copy-and-streaming/README.md) — This paper describes how the context proxies work in another task.
- [Application and Request Lifecycle](../../features/application-and-request-lifecycle/README.md) — This paper shows when the context proxies are available in a request.
- [Session Open](../../features/sessions-and-secure-cookies/session-open/README.md) — This paper describes how the session proxy sets the accessed flag.
- [Configuration](../../features/configuration/README.md) — This paper describes how code reads the configuration through the context proxy for the current application.

## Description

**The five context proxies.** Flask gives five context proxies. Each proxy forwards to one object in the active context.

| Context proxy | Object | Works in |
|---|---|---|
| Application proxy | The current application | Each context |
| Namespace proxy | The shared namespace | Each context |
| Request proxy | The current request | Request context only |
| Session proxy | The session | Request context only |
| Context proxy for the context | The active context itself | Each context |

**Properties.**

- A context proxy keeps no value. It finds the active context each time your code uses it.
- Two concurrent tasks see different objects through the same context proxy.
- If no context is active, the context proxy raises an error. For the application proxy, the error message tells you how to push an application context.
- When the code needs the real object, for example to give it to another task, it can ask the context proxy for it.

**The difference from a global value.** A real global value has one value for the full process. Thus one request can change the data of another request. A context proxy has one value for each task, because each task has its own active context.

## Conclusion

A context proxy looks like a global value, but it always reads the active context of the current task.
