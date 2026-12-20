---
title: Application Context
aliases: [app context]
sources:
  - src/flask/ctx.py
  - src/flask/app.py
  - src/flask/cli.py
---

```mermaid
flowchart LR
    CTX["Context"] --> AC["Application context"]
    CTX --> RC["Request context"]
    AC --> HAS["Holds: the application, the shared namespace, a route table bound to the server name"]
    AC --> NOT["Does not hold: a request or a session"]
```

## Abstract

An application context is a [context](../README.md) that has no request data.

## Introduction

Some code needs the current application but does not handle a web request. Examples are a command of the command-line tool, a database setup script, and a test of a helper function. This code runs in an application context. People also say "app context".

## Related Work

- Parent: [Context](../README.md) — This entry compares the application context with the request context.
- [Request Context](../request-context/README.md) — This entry describes the other form of the context.
- [The Context System](../../../features/the-context-system/README.md) — This paper describes which objects each form of the context holds.
- [Proxy Lookup](../../../features/the-context-system/proxy-lookup/README.md) — This paper describes which context proxies work in an application context.
- [URL Building](../../../features/routing-and-url-building/url-building/README.md) — This paper describes URL building outside a request, which needs the server name.
- [Configuration](../../../features/configuration/README.md) — This paper describes the configuration, which code can read in an application context.

## Description

**Where it comes from.** An application context starts in one of these ways:

- The command-line tool pushes one for each command.
- Setup code or a test pushes one explicitly.

**What it gives.** In an application context, the context proxies for the current application and the shared namespace work. The context proxies for the request and the session raise an error, because there is no request. Thus code that must work in both forms must not read the request without a check.

**URL building.** The route table of an application context is bound to the server name in the configuration. If the server name is not set, Flask cannot build URLs in an application context. A built URL is absolute by default, with the scheme and the host.

**Teardown.** When Flask pops an application context, it runs only the application teardown hooks. It does not run the request teardown hooks, because there is no request.

**The difference from the request context.** A request context also holds the current application and a shared namespace. Thus each request context also passes the test "is an application context active?". But in these papers, an application context is only the form without request data.

## Conclusion

An application context is the context for work that has an application but no request.
