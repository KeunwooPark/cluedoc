---
title: Hook
aliases: [callback]
sources:
  - src/flask/sansio/scaffold.py
  - src/flask/sansio/app.py
  - src/flask/sansio/blueprints.py
  - src/flask/app.py
  - src/flask/ctx.py
---

```mermaid
flowchart LR
    B["Before-request hooks"] --> V["View function"]
    V --> A["After-request hooks"]
    A --> S["Response sent"]
    S --> T["Teardown hooks"]
    E["Error handlers"] -. "only on an exception" .-> A
```

## Abstract

A hook is a registered function that Flask calls at a fixed point in the request pipeline or at the end of a [context](../context/README.md).

## Introduction

Hooks let your code run before and after each view function without a change to the view function. Examples are a login check, a response header for all pages, and the cleanup of a database connection. Several features register hooks or run them. Thus the kinds of hooks and their order need one definition. People also say "callback".

## Related Work

- Parent: [Terms](../README.md) — This index lists all terms.
- [Context](../context/README.md) — This entry describes the context, whose pop runs the teardown hooks.
- [Application and Request Lifecycle](../../features/application-and-request-lifecycle/README.md) — This paper gives the full order of the hooks in the request pipeline.
- [Blueprints](../../features/blueprints/README.md) — This paper describes hooks with the scope of one blueprint.
- [Routing and URL Building](../../features/routing-and-url-building/README.md) — This paper describes why the before-request hooks also run for a request that gets a 404 error.
- [The Context System](../../features/the-context-system/README.md) — This paper describes the teardown at the last pop of a context.
- [Sessions and Secure Cookies](../../features/sessions-and-secure-cookies/README.md) — This paper describes the session save, which comes after the after-request hooks.

## Description

**The kinds of hooks.** The table compares them.

| Kind of hook | When Flask calls it | What it can do |
|---|---|---|
| Before-request hook | Before the view function | Return a value. Then Flask uses it as the response and skips the view function. |
| After-request hook | After Flask makes the response | Change or replace the response |
| After-request hook for one request | Before the other after-request hooks, in one request only | Change or replace the response |
| Request teardown hook | At the last pop of a request context | Clean up. It gets the unhandled error, if one occurred. |
| Application teardown hook | At the last pop of each context, also for commands | Clean up. It gets the unhandled error, if one occurred. |

**Scope.** You can register most hooks on the application or on a blueprint. A hook on a blueprint runs only for requests to the routes of that blueprint. A blueprint can also register a hook for all requests of the application. Application teardown hooks exist only on the application.

**Teardown hooks always run.** After-request hooks do not run if an unhandled error stops the request and Flask raises it again. But teardown hooks always run. If one teardown hook fails, Flask still runs the others and raises the errors together at the end.

**Terms that are easy to confuse with a hook.**

- An error handler runs only when an exception occurs. It chooses the response for that exception. It is not a hook.
- A signal only tells listeners that an event occurred. A listener cannot change the response.
- A URL value preprocessor and a URL default function work on the values of a URL, not on the request or the response.

## Conclusion

A hook is code that Flask runs at a fixed point of each request, and the teardown hooks are the only hooks that always run.
