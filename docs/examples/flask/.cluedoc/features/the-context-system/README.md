---
title: The Context System
sources:
  - src/flask/ctx.py
  - src/flask/globals.py
  - src/flask/helpers.py
  - src/flask/app.py
---

```mermaid
flowchart LR
    PP["Context Push and Pop"] -->|"makes a context active"| CTX[("Active context of the task")]
    PL["Proxy Lookup"] -->|"reads"| CTX
    CS["Context Copy and Streaming"] -->|"pushes it again in other code"| CTX
    CODE["Your code"] --> PL
```

## Abstract

The context system makes four objects available to your code: the current application, the current request, the session, and a shared namespace. It has three parts. Context push and pop make a [context](../../terms/context/README.md) active for one unit of work. Proxy lookup lets your code reach the objects of the active context through [context proxies](../../terms/context-proxy/README.md). Context copy and streaming keep a context available for code that runs after the request or in another task.

## Introduction

Convenience and concurrency often conflict. Code that refers to "the request" is easy to write. But a server handles many requests at the same time. A simple shared variable can let one request change the data of another request. The context system solves this problem.

Flask keeps one context for each unit of work. A unit of work is one request or one command. The context proxies always forward to the context that is active in the current task. Thus the context proxies look like single global values, but they act as values for each request.

## Related Work

- Parent: [Flask](../../README.md) — This paper gives the overview of the project.
- Child: [Context Push and Pop](./context-push-and-pop/README.md) — This paper describes how a context becomes active, and the teardown at the end.
- Child: [Proxy Lookup](./proxy-lookup/README.md) — This paper describes how a context proxy finds the active context of the current task.
- Child: [Context Copy and Streaming](./context-copy-and-streaming/README.md) — This paper describes how code that runs later or in another task gets the context.
- [Application and Request Lifecycle](../application-and-request-lifecycle/README.md) — This paper shows the push and the pop at the two ends of each request.
- [Sessions and Secure Cookies](../sessions-and-secure-cookies/README.md) — This paper describes the session, which is one of the objects in the context.
- [Routing and URL Building](../routing-and-url-building/README.md) — This paper describes the route match that the context does when Flask pushes it.

## Description

### One context, two forms

One type of context holds both application data and request data. If the context has request data, it is a [request context](../../terms/context/request-context/README.md). If the context has no request data, it is an [application context](../../terms/context/application-context/README.md). Flask pushes a new context for each request and each command.

| Object in the context | Application context | Request context |
|---|---|---|
| Current application | Yes | Yes |
| Shared namespace | Yes | Yes |
| Current request | No | Yes |
| Session | No | Yes |

The shared namespace is a general place for your own data. Use it for values that you calculate one time and use again in the same unit of work, such as a database connection. The namespace exists only while its context exists. Thus data does not go from one request to the next request.

### How the parts work together

A context passes through the same stages in each unit of work. The push makes it active, your code reads it through the proxies, and the pop removes it. Some code must run after the pop or in another task. That code pushes the context again, or pushes a copy.

```mermaid
sequenceDiagram
    participant Pipe as Request pipeline
    participant Ctx as Context
    participant Proxy as Context proxy
    participant Other as Other task
    Pipe->>Ctx: Push
    Proxy->>Ctx: Get the request of this task
    Pipe->>Other: Start a task with a copy of the context
    Other->>Ctx: Push the copy in the other task
    Pipe->>Ctx: Pop and run the teardown hooks
```

### The parts

**Context Push and Pop.** The push makes a context active, opens the session, and matches the route. The pop runs the teardown [hooks](../../terms/hook/README.md) and restores the previous context. The context counts nested pushes, and the cleanup runs only at the last pop. See [Context Push and Pop](./context-push-and-pop/README.md).

**Proxy Lookup.** A context proxy does a lookup each time your code uses it. Python keeps a separate active context for each thread and each asynchronous task. Thus two requests that run at the same time see two different contexts. See [Proxy Lookup](./proxy-lookup/README.md).

**Context Copy and Streaming.** A background task or a streamed response can run after the view function returns. Flask can copy the context to another task, or keep the context active while a response streams. Both have rules for the request body and the session. See [Context Copy and Streaming](./context-copy-and-streaming/README.md).

## Conclusion

The context system gives Flask its simple programming model. The context proxies look like single global values, but each task sees its own context. Start with [Context Push and Pop](./context-push-and-pop/README.md), then read [Proxy Lookup](./proxy-lookup/README.md). Read [Context Copy and Streaming](./context-copy-and-streaming/README.md) before you use the context outside the view function.
