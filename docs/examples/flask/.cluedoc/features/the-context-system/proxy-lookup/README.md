---
title: Proxy Lookup
sources:
  - src/flask/globals.py
  - src/flask/ctx.py
---

```mermaid
sequenceDiagram
    participant Task
    participant Var as Context variable
    participant Proxy as Context proxy
    Task->>Var: Push the context
    Task->>Proxy: Read the request
    Proxy->>Var: Get the active context of this task
    Var-->>Proxy: Active context
    Proxy-->>Task: Request of this task
    Task->>Var: Pop the context
```

## Abstract

Proxy lookup is how a [context proxy](../../../terms/context-proxy/README.md) finds its object. A context proxy does not hold a value. Each time your code uses it, it gets the active [context](../../../terms/context/README.md) of the current task and forwards the access to one object in that context. Python keeps a separate active context for each thread and each asynchronous task. Thus each request sees its own objects.

## Introduction

Flask gives your code the current request, the session, the current application, and the shared namespace as names that you import one time. These names must give different objects to different requests that run at the same time. Proxy lookup makes this possible. It is also the reason for the error when code uses a proxy outside a context.

## Related Work

- Parent: [The Context System](../README.md) — This paper shows how proxy lookup works with the push, the pop, and the copy.
- [Context Push and Pop](../context-push-and-pop/README.md) — This paper describes how a context becomes the active context.
- [Context Copy and Streaming](../context-copy-and-streaming/README.md) — This paper describes how another task gets a context for its proxies.
- [Session Open](../../sessions-and-secure-cookies/session-open/README.md) — This paper describes the session that the session proxy gives.
- [Configuration](../../configuration/README.md) — This paper describes the configuration, which code reads through the application proxy.

## Description

### The proxies

Flask has five context proxies. Each proxy forwards to one object of the active context.

| Context proxy | Object | Available in |
|---|---|---|
| Application proxy | The application object | [Application context](../../../terms/context/application-context/README.md) and [request context](../../../terms/context/request-context/README.md) |
| Namespace proxy | The shared namespace | Application context and request context |
| Context proxy for the context | The active context | Application context and request context |
| Request proxy | The request object | Request context only |
| Session proxy | The session | Request context only |

### Isolation for each task

Flask keeps the active context in a context variable. Python keeps a separate value of a context variable for each thread and each asynchronous task. When Flask pushes a context, the context variable points to it in the current task. When Flask pops the context, the context variable gets its previous value back.

```mermaid
flowchart LR
    subgraph T1 ["Task 1"]
        P1["Request proxy"] --> C1["Context of request A"]
    end
    subgraph T2 ["Task 2"]
        P2["Request proxy"] --> C2["Context of request B"]
    end
```

Thus the same proxy gives request A in one task and request B in another task. A new task does not see the context of the task that started it. Read [Context Copy and Streaming](../context-copy-and-streaming/README.md) for this case.

### The session through the proxy

When your code gets the session through the session proxy, the context sets the accessed flag of the session. Later, the session save reads this flag. If the flag is set, the response tells caches that it depends on the cookie.

### The shared namespace

The shared namespace acts as an object with free attributes. You can set, read, and remove values on it. It also has methods to get a value with a default and to remove a value. Each context makes its own new namespace. Thus a value does not go from one request to the next request.

### Failure cases

Proxy lookup has these rules for failures:

- If no context is active, each proxy raises an error. The error for the application proxy tells you to push an application context.
- If an application context is active but it has no request, the request proxy and the session proxy raise an error.
- If code needs the real object, not the proxy, it can ask the proxy for it. This is necessary, for example, when code sends the object to another task.

## Conclusion

A context proxy is a lookup, not a value. It reads the active context of the current task each time your code uses it. Read [Context Copy and Streaming](../context-copy-and-streaming/README.md) to use the proxies in another task. Go back to [The Context System](../README.md) for the overview.
