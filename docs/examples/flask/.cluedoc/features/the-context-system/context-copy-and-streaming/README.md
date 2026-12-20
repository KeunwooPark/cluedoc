---
title: Context Copy and Streaming
sources:
  - src/flask/ctx.py
  - src/flask/helpers.py
---

```mermaid
flowchart TD
    VIEW["View function in a request"] --> Q{"Where does the other code run?"}
    Q -->|"in another task"| COPY["Copy the context"]
    COPY --> PUSHC["Push the copy in the new task"]
    Q -->|"in a streamed response"| KEEP["Keep the same context"]
    KEEP --> PUSHN["Push it again while the response streams"]
    PUSHC --> USE["Proxies give the request and the session"]
    PUSHN --> USE
```

## Abstract

Some code that starts in a request runs outside the normal life of the request. A background task runs in another task, and a streamed response runs after the view function returns. Flask has two tools for these cases. A context copy pushes a copy of the [request context](../../../terms/context/request-context/README.md) in another task. A streamed response can keep the same context active while it makes its body.

## Introduction

The [context proxies](../../../terms/context-proxy/README.md) read the active context of the current task. A new task has no active context. Also, the request pipeline pops the context after it sends the start of the response. Thus, without help, code in a new task or in a streamed body cannot use the request or the session.

Both tools solve this problem, but both have limits. Often it is easier to give the necessary data to the other code directly.

## Related Work

- Parent: [The Context System](../README.md) — This paper shows how the copy and the streaming tools work with the push and the lookup.
- [Context Push and Pop](../context-push-and-pop/README.md) — This paper describes the nested pushes that a streamed response uses.
- [Proxy Lookup](../proxy-lookup/README.md) — This paper describes why a new task does not see the context.
- [Session Save](../../sessions-and-secure-cookies/session-save/README.md) — This paper describes when Flask writes the session cookie.
- [Request and Response Objects](../../application-and-request-lifecycle/request-and-response-objects/README.md) — This paper describes the streamed response that a generator makes.

## Description

### Context copy

A context copy is a new context with the same application, the same request, and the same session as the original. The copy uses the current session data, not a new load from the cookie. The copy gets a new shared namespace, thus values in the namespace of the original do not go to the copy. You mark a function in a view function, and the function runs in a copy of the active context. Each call of the function pushes a new copy, thus each worker acts independently.

```mermaid
sequenceDiagram
    participant View as View function
    participant Task as New task
    participant Copy as Copied context
    View->>Task: Start the marked function
    View-->>View: Return the response
    Task->>Copy: Push a copy of the context
    Task->>Copy: Read the request and the session
    Task->>Copy: Pop the copy
```

### Streaming with the context

A streamed response makes its body after the view function returns. You can mark the generator of the body in the view function. Then Flask pushes the same context again at once, before the view function returns. This is a nested push, thus the session does not open again and the route match does not run again. The pop at the end of the request pipeline does not run the cleanup. The cleanup runs when the generator ends.

### Rules

Both tools share the same rules, because the response can go out before the other code runs. Obey these rules:

1. Read the request body before the other code starts. Otherwise, two tasks can read the same body at the same time.
2. Read the session in the view function, if the other code reads it. Then Flask adds the cache header to the response.
3. Do not change the session in the other code. Flask can write the session cookie before the other code runs.
4. Set all headers before the streamed body starts. A server cannot send headers after the body starts.

### Failure cases

Both tools need an active request context when you mark the function or the generator. If no context is active, Flask raises an error. The two tools have different effects on the teardown:

- A copy has its own push and pop. Thus the teardown [hooks](../../../terms/hook/README.md) run for the original context and again for each copy. The original context can close a resource before the copy uses it.
- A streamed response delays the teardown of the original context until the generator ends. Thus the resources stay open while the body streams.

## Conclusion

A context copy gives the request and the session to another task. A marked generator keeps the context for a streamed response. Both tools let the response go out first, thus read the request and the session in the view function. Go back to [The Context System](../README.md) for the overview.
