---
title: Request Pipeline
sources:
  - src/flask/app.py
  - src/flask/ctx.py
  - src/flask/signals.py
---

```mermaid
flowchart TD
    START["Raw request"] --> PUSH["Push the context"]
    PUSH --> SIG1["Signal: request started"]
    SIG1 --> URLP["Run the URL value preprocessors"]
    URLP --> PRE["Run the before-request hooks"]
    PRE -->|"a hook returns a value"| FIN
    PRE -->|"no hook returns a value"| DISP["Call the view function"]
    DISP --> FIN["Make the response"]
    FIN --> POST["Run the after-request hooks"]
    POST --> SAVE["Save the session"]
    SAVE --> SIG2["Signal: request finished"]
    SIG2 --> SEND["Return the response"]
    SEND --> POP["Pop the context"]
    POP --> TD["Run the teardown hooks"]
    PRE -.->|"exception"| ERR["Error handling"]
    DISP -.->|"exception"| ERR
    ERR --> FIN
```

## Abstract

The request pipeline is the fixed sequence of steps that Flask runs for each request. It starts when the web server gives a raw request to the application. It ends when Flask pops the [request context](../../../terms/context/request-context/README.md) and runs the teardown [hooks](../../../terms/hook/README.md). The order of the steps and the order of the hooks are always the same.

## Introduction

Your code runs at many points of a request: in hooks, in the view function, and in cleanup functions. Each point has different data available. For example, the response exists only after the view function returns. Thus you must know the order of the steps to put your code in the correct place.

The request pipeline gives this order. It also gives the order of the hooks when the application and several blueprints register hooks for the same point.

## Related Work

- Parent: [Application and Request Lifecycle](../README.md) — This paper shows how the request pipeline works with the other parts of a request.
- [Request and Response Objects](../request-and-response-objects/README.md) — This paper describes the step that makes the response.
- [Error Handling](../error-handling/README.md) — This paper describes the path that an exception takes out of the pipeline.
- [Context Push and Pop](../../the-context-system/context-push-and-pop/README.md) — This paper describes the push at the start and the teardown at the end.
- [Request Matching](../../routing-and-url-building/request-matching/README.md) — This paper describes the route match that occurs at the push.
- [Session Save](../../sessions-and-secure-cookies/session-save/README.md) — This paper describes the session save after the after-request hooks.
- [Blueprint Scope](../../blueprints/blueprint-scope/README.md) — This paper describes which blueprint hooks run for a request.

## Description

### The steps

Each request goes through the same steps:

1. Flask makes a request context with the request data and pushes it.
2. The push opens the session and matches the request to a route. If the match fails, the context keeps the routing error for later.
3. Flask sends the "request started" signal.
4. Flask runs the URL value preprocessors and then the before-request hooks.
5. If a before-request hook returns a value, Flask uses that value as the response and does not call the view function.
6. Otherwise, Flask raises the routing error, if one exists. If no error exists, Flask calls the view function of the matched [endpoint](../../../terms/endpoint/README.md).
7. Flask changes the return value into a response object.
8. Flask runs the after-request hooks and then saves the session onto the response.
9. Flask sends the "request finished" signal and returns the response to the web server.
10. Flask pops the request context. The pop runs the teardown hooks and closes the request.

Because the routing error waits until step 6, the before-request hooks also run for a request that gets a 404 error.

### The order of the hooks

The hooks run in a fixed order between the application and its blueprints. A request to a nested blueprint has a chain of blueprints, from the outer blueprint to the inner blueprint.

| Hook | Order of the scopes | Order in one scope |
|---|---|---|
| URL value preprocessor | Application, then outer to inner blueprint | Order of registration |
| Before-request hook | Application, then outer to inner blueprint | Order of registration |
| After-request hook | Inner to outer blueprint, then application | Reverse order of registration |
| Request teardown hook | Inner to outer blueprint, then application | Reverse order of registration |
| Application teardown hook | Application only | Reverse order of registration |

A view function can also add an after-request hook for only the current request. These hooks run before all other after-request hooks, in the order that the view function added them.

```mermaid
flowchart LR
    subgraph Before ["Before the view function"]
        A1["Application"] --> B1["Outer blueprint"] --> C1["Inner blueprint"]
    end
    subgraph After ["After the view function"]
        X["This request only"] --> C2["Inner blueprint"] --> B2["Outer blueprint"] --> A2["Application"]
    end
    Before --> V["View function"] --> After
```

### Signals

Flask sends a signal at fixed points of the request pipeline. A signal only tells listeners that an event occurred. A listener cannot change the response. The signals are:

- "Request started", before the hooks run.
- "Request finished", after the session save.
- "Request exception", when an exception has no error handler.
- "Request tearing down", after the request teardown hooks.

### Asynchronous functions

The request pipeline is synchronous. If a view function or a hook is an asynchronous function, Flask runs it to completion before the next step. Thus the order of the steps does not change.

### Failure cases

The request pipeline has these rules for failures:

- If a hook or the view function raises an exception, Flask sends it to error handling. The return value of the error handler goes to step 7.
- If Flask raises an unhandled exception again, the after-request hooks and the session save do not run. But the pop and the teardown hooks still run.
- If a teardown hook fails, the other teardown hooks still run. Flask collects the errors and raises them together at the end.

Thus you can open a resource, such as a database connection, in a before-request hook and close it in a teardown hook.

## Conclusion

The request pipeline gives each request the same ten steps and the same order of hooks. Only the teardown hooks run in all cases. Read [Error Handling](../error-handling/README.md) to see what occurs when a step fails. Read [Context Push and Pop](../../the-context-system/context-push-and-pop/README.md) for the details of the first and the last step.
