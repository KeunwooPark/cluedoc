---
title: Request Matching
sources:
  - src/flask/ctx.py
  - src/flask/app.py
---

```mermaid
flowchart TD
    IN["Request arrives"] --> BIND["Make the context and bind the route table"]
    BIND --> PUSH["Push the context"]
    PUSH --> SESS["Open the session"]
    SESS --> TRY{"Does a URL rule match?"}
    TRY -->|"no"| NF["Keep a 404 error"]
    TRY -->|"yes, but wrong method"| NA["Keep a 405 error"]
    TRY -->|"no final slash"| RD["Keep a redirect"]
    TRY -->|"yes"| RES["Store the endpoint and URL values"]
    NF --> LATER["Raise it at dispatch"]
    NA --> LATER
    RD --> LATER
    RES --> AUTO{"Automatic OPTIONS request?"}
    AUTO -->|"yes"| OPT["Reply with the allowed methods"]
    AUTO -->|"no"| CALL["Call the view function"]
```

## Abstract

Request matching finds the URL rule for the path and the method of a request. A successful match gives an [endpoint](../../../terms/endpoint/README.md) and the URL values. A failed match gives a routing error, such as "not found" or "method not allowed". Flask does the match when it pushes the [request context](../../../terms/context/request-context/README.md), but it raises a routing error only when it dispatches the request.

## Introduction

Each request must reach exactly one view function, or get a clear error. The match must handle the host, the path, the method, and the final slash of a path. It must also tell the difference between a path that does not exist and a path that does not accept the method.

Flask separates the match from the response to a failed match. Thus the [hooks](../../../terms/hook/README.md) before the view function run for all requests, also for requests that fail to match.

## Related Work

- Parent: [Routing and URL Building](../README.md) — This paper shows how matching uses the shared route table.
- [Route Registration](../route-registration/README.md) — This paper describes the URL rules, the methods, and the converters that matching uses.
- [URL Building](../url-building/README.md) — This paper describes the opposite direction, from an endpoint to a URL.
- [Request Pipeline](../../application-and-request-lifecycle/request-pipeline/README.md) — This paper shows the dispatch step, where Flask raises a routing error.
- [Context Push and Pop](../../the-context-system/context-push-and-pop/README.md) — This paper describes the push that starts the match.
- [Session Open](../../sessions-and-secure-cookies/session-open/README.md) — This paper describes the session, which Flask opens before the match.

## Description

### Binding

Before the push, Flask makes the request context and binds the route table to the request. The bound route table knows the host, the scheme, and the root path of the request. If the configuration has a list of trusted hosts, Flask checks the host of the request against that list here. If the host is not trusted, Flask keeps the error, and the request gets a "bad request" response.

Subdomain matching is off by default. Then Flask matches all requests as if they use the default subdomain. The server name in the configuration does not limit which hosts Flask accepts.

### The match

At the push, the request context opens the session first. Thus a custom converter can read the session. After that, the request context matches the path and the method against the route table. Flask does the match only at the first push of a context.

### The results of a match

A successful match stores the URL rule, the endpoint, and the URL values on the request. A failed match does not stop the request immediately. Flask keeps the routing error and raises it at dispatch, after the before-request hooks.

| Result | Cause | Response |
|---|---|---|
| Match | A URL rule accepts the path and the method | Flask calls the view function |
| Not found | No URL rule accepts the path | 404 error |
| Method not allowed | A URL rule accepts the path, but not the method | 405 error |
| Redirect | The URL rule ends with a slash, but the path does not | Redirect to the path with the slash |
| Automatic OPTIONS | The method is OPTIONS and the URL rule has automatic OPTIONS | Flask replies with the allowed methods |

```mermaid
sequenceDiagram
    participant Ctx as Request context
    participant Pipe as Request pipeline
    participant Hooks as Before-request hooks
    participant View as View function
    Ctx->>Ctx: Match fails, keep the 404 error
    Pipe->>Hooks: Run the hooks
    Hooks-->>Pipe: No value
    Pipe->>Pipe: Raise the 404 error
    Note over View: The view function does not run
```

### Failure cases

The match has these rules for failures:

- A 404 error or a 405 error goes to error handling. An error handler for that status code can change the response.
- A redirect for a final slash does not go to the error handlers. Flask always sends it as a redirect.
- If a before-request hook returns a value, Flask uses that value. Then Flask does not raise the routing error.

## Conclusion

Request matching runs at the push and stores either a match or a routing error. Flask raises the routing error only at dispatch, thus the before-request hooks run for every request. Read [Error Handling](../../application-and-request-lifecycle/error-handling/README.md) to see how a 404 error becomes a response. Read [URL Building](../url-building/README.md) for the opposite direction.
