---
title: Request Context
sources:
  - src/flask/ctx.py
  - src/flask/app.py
---

```mermaid
flowchart LR
    CTX["Context"] --> AC["Application context"]
    CTX --> RC["Request context"]
    RC --> HAS["Holds: the application, the shared namespace, the request, the session, a route table bound to the request"]
    RC --> ONCE["Hooks for this request only"]
```

## Abstract

A request context is a [context](../README.md) that has request data, and Flask makes one for each web request.

## Introduction

The view functions and the hooks of a request read the request and the session. They get these objects from the request context. Flask makes the request context from the raw request data, pushes it at the start of the request, and pops it at the end. A test can also make a request context from test data, without a web server.

## Related Work

- Parent: [Context](../README.md) — This entry compares the request context with the application context.
- [Application Context](../application-context/README.md) — This entry describes the other form of the context.
- [The Context System](../../../features/the-context-system/README.md) — This paper describes the push, the pop, and the copy of a context.
- [Application and Request Lifecycle](../../../features/application-and-request-lifecycle/README.md) — This paper shows where the request pipeline pushes and pops the request context.
- [Routing and URL Building](../../../features/routing-and-url-building/README.md) — This paper describes the route match at the first push.
- [Sessions and Secure Cookies](../../../features/sessions-and-secure-cookies/README.md) — This paper describes how the request context opens the session.

## Description

**The first push.** At the first push, a request context does these steps in this order:

1. It becomes the active context of the current task.
2. It opens the session through the session interface.
3. It matches the request to a route, or it keeps the routing error for later.

**What it holds.** A request context holds all objects of an application context. It also holds the request, the session, and a list of after-request hooks for this request only. It notes when your code reads the session, because the session interface needs this information for the cache headers.

**Teardown.** At the last pop, the request context runs the request teardown hooks and closes the request. Then it runs the application teardown hooks.

**The difference from the application context.** An application context has no request. Thus the request, the session, and the route match do not exist in it. The default form of a built URL is also different. In a request context, Flask builds a URL with only the path.

**Example.** A web server gives a request for a page to the application. Flask makes a request context for it and pushes it. The view function reads a form field from the request and a user identifier from the session. After the response, Flask pops the request context, and a teardown hook closes the database connection.

## Conclusion

A request context is the context of one web request, and it is the only form that holds the request and the session.
