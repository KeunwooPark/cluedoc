---
title: Context
sources:
  - src/flask/ctx.py
  - src/flask/globals.py
  - src/flask/app.py
---

```mermaid
flowchart TD
    CTX["Context"]
    CTX -->|"has request data"| RC["Request context"]
    CTX -->|"has no request data"| AC["Application context"]
    RC --> RW["Each web request and each test request"]
    AC --> AW["Each command, and setup code that pushes a context"]
```

## Abstract

A context is the object that holds the current application and its data for one unit of work, such as one request or one command.

## Introduction

Most features of Flask read the current application, the current request, or the session. They do not get these objects as parameters. They get them from the context that is active in the current task. Thus a reader must know what a context holds and when it exists.

The context has two forms. A context with request data is a request context. A context without request data is an application context. In current Flask, the two forms are one type of object.

## Related Work

- Parent: [Terms](../README.md) — This index lists all terms.
- [Application Context](./application-context/README.md) — This entry describes the form without request data.
- [Request Context](./request-context/README.md) — This entry describes the form with request data.
- [Context Proxy](../context-proxy/README.md) — This entry describes the objects that read from the active context.
- [The Context System](../../features/the-context-system/README.md) — This paper describes the parts that push, read, and copy a context.
- [Context Push and Pop](../../features/the-context-system/context-push-and-pop/README.md) — This paper describes how a context becomes active and how its teardown runs.
- [Proxy Lookup](../../features/the-context-system/proxy-lookup/README.md) — This paper describes how each task finds its active context.
- [Application and Request Lifecycle](../../features/application-and-request-lifecycle/README.md) — This paper shows the push and the pop at the two ends of a request.
- [Routing and URL Building](../../features/routing-and-url-building/README.md) — This paper describes the route table that each context binds.
- [URL Building](../../features/routing-and-url-building/url-building/README.md) — This paper describes how the active context decides the form of a URL.
- [Configuration](../../features/configuration/README.md) — This paper describes how code reads the configuration through the active context.

## Description

**Properties.** Each context has these properties:

- It belongs to one application.
- It has its own shared namespace for the data of the code.
- It has a route table that is bound to the request, or to the server name in the configuration if that is set.
- It becomes active when Flask pushes it, and it stops when Flask pops it.
- In one task, only one context is active at a time. The previous context comes back after a pop.

**How the two forms differ.** The table compares the two child terms.

| Property | Application context | Request context |
|---|---|---|
| Has request data | No | Yes |
| Usual origin | A command, or setup code that pushes it | A web request, or a test request |
| Current application and shared namespace | Available | Available |
| Request and session | Not available | Available |
| Route match at the first push | No | Yes |
| Default form of a built URL | Absolute URL | Path only |
| Teardown hooks at the last pop | Application teardown hooks | Request teardown hooks, then application teardown hooks |

**A frequent confusion.** In the code, the one type of context has the name of the application context. Also, the test "is an application context active?" is true in a request context. Thus some texts use "application context" for each context. In these papers, "application context" means only a context without request data. Use "context" when you mean both forms.

**One context for each unit of work.** Flask pushes a new context for each request and each command. A request does not use a context that is already active. For example, if a test pushes an application context and then sends a request, the request gets its own request context.

## Conclusion

A context is one object for one unit of work, and the request data decides its form. Read [Request Context](./request-context/README.md) and [Application Context](./application-context/README.md) for the details of each form.
