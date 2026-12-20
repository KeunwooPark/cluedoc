---
title: Context Push and Pop
sources:
  - src/flask/ctx.py
  - src/flask/app.py
---

```mermaid
stateDiagram-v2
    [*] --> Inactive
    Inactive --> Active: first push
    Active --> Active: nested push or pop
    Active --> Cleanup: last pop
    Cleanup --> Inactive: teardown hooks run
    Inactive --> [*]
```

## Abstract

A push makes a [context](../../../terms/context/README.md) the active context of the current task. A pop makes it inactive again and runs the cleanup. Flask pushes a context at the start of each request and each command, and it pops the context at the end. The context counts its pushes, and only the last pop runs the cleanup.

## Introduction

The objects of a request must be available from the start of a request to its end. After the end, the resources of the request must close. The push and the pop mark these two points. All other steps of a request occur between them.

The push and the pop have fixed rules. These rules decide when the session opens, when the route match occurs, and in which order the teardown [hooks](../../../terms/hook/README.md) run.

## Related Work

- Parent: [The Context System](../README.md) — This paper shows how the push and the pop work with the other parts of the context system.
- [Proxy Lookup](../proxy-lookup/README.md) — This paper describes how code reads the context between the push and the pop.
- [Context Copy and Streaming](../context-copy-and-streaming/README.md) — This paper describes the nested pushes for streaming and the copies for other tasks.
- [Request Pipeline](../../application-and-request-lifecycle/request-pipeline/README.md) — This paper shows the push as the first step and the pop as the last step of a request.
- [Request Matching](../../routing-and-url-building/request-matching/README.md) — This paper describes the route match that the push starts.
- [Session Open](../../sessions-and-secure-cookies/session-open/README.md) — This paper describes how the session opens at the push.

## Description

### The push

The push occurs when Flask starts a request or a command. Setup code and tests can also push a context. At the first push, the context does these steps:

1. It becomes the active context of the current task.
2. It sends the "context pushed" signal.
3. If the context has a request, it opens the session.
4. If the context has a request, it matches the request to a route.

The session opens before the match. Thus a custom URL converter can read the session. Flask makes the context before the push, and at that time it binds the route table to the request.

### Nested pushes

In some cases, such as streaming or tests, Flask pushes the same context more than one time. The context counts these pushes. A nested push does not send the signal again, open the session again, or match the route again. Each pop decreases the count. The cleanup runs only when the count goes back to zero.

```mermaid
flowchart LR
    P1["Push: count 1"] --> P2["Nested push: count 2"]
    P2 --> Q1["Pop: count 1, no cleanup"]
    Q1 --> Q2["Pop: count 0, cleanup runs"]
```

### The pop and the teardown

When the last pop occurs, the context does the cleanup in this order:

1. If the context has a request, it runs the request teardown hooks.
2. If the context has a request, it closes the request.
3. It runs the application teardown hooks.
4. It restores the previous context.
5. It sends the "context popped" signal.

Each teardown hook gets the unhandled error of the request, if one occurred. The teardown hooks run in the reverse order of registration. The application teardown hooks run for each context, also for the context of a command.

### Failure cases

The push and the pop have these rules for failures:

- If code pops a context that is not pushed, Flask raises an error.
- If code pops a context that is not the active context, Flask raises an error. Thus the pushes and the pops must match in order.
- If a teardown step fails, the other steps still run. Flask collects the errors and raises them together after all steps run.

Thus one failed teardown hook does not stop the other teardown hooks.

## Conclusion

A push makes a context active, opens the session, and matches the route. Only the last pop runs the cleanup, and all cleanup steps run also when one of them fails. Read [Proxy Lookup](../proxy-lookup/README.md) to see how your code reads the active context. Go back to [The Context System](../README.md) for the overview.
