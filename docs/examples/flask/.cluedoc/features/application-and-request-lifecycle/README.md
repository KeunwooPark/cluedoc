---
title: Application and Request Lifecycle
sources:
  - src/flask/app.py
  - src/flask/sansio/app.py
  - src/flask/sansio/scaffold.py
  - src/flask/ctx.py
  - src/flask/wrappers.py
  - src/flask/helpers.py
---

```mermaid
flowchart LR
    SRV["Web server"] --> APP["Application object"]
    APP --> PIPE["Request Pipeline"]
    PIPE --> OBJ["Request and Response Objects"]
    PIPE -. "exception" .-> ERR["Error Handling"]
    ERR --> OBJ
    OBJ --> SRV
```

## Abstract

This feature is the center of Flask. It has one application object and three parts that work on each request. The request pipeline runs a fixed sequence of steps. The request and response objects carry the data in and out. Error handling makes a response when a step fails. This paper shows how these parts work together. The child papers give the rules of each part.

## Introduction

A web application has two different jobs. In the setup phase, the author registers what the application can do. In the serving phase, the application answers many independent requests. Flask does both jobs with one object. The object is a registry during the setup phase and a request processor during the serving phase.

The order of the steps in a request is a contract. If you know this order, you know where your code runs. You also know when the [context proxies](../../terms/context-proxy/README.md) are available, because they read the active [context](../../terms/context/README.md). This paper gives the order at a high level. Read the child papers for the exact rules.

## Related Work

- Parent: [Flask](../../README.md) — This paper gives the overview of the project.
- Child: [Request Pipeline](./request-pipeline/README.md) — This paper gives the steps of a request and the order of the hooks.
- Child: [Request and Response Objects](./request-and-response-objects/README.md) — This paper describes how a return value becomes a response, and the limits on request data.
- Child: [Error Handling](./error-handling/README.md) — This paper describes how Flask finds an error handler, and what occurs when no handler exists.
- [Routing and URL Building](../routing-and-url-building/README.md) — This paper describes the route match that selects the view function.
- [The Context System](../the-context-system/README.md) — This paper describes the context that Flask pushes at the start and pops at the end.
- [Sessions and Secure Cookies](../sessions-and-secure-cookies/README.md) — This paper describes the session that Flask opens and saves in each request.
- [Blueprints](../blueprints/README.md) — This paper describes how blueprints add hooks and error handlers with a smaller scope.
- [Configuration](../configuration/README.md) — This paper describes the settings that control the request pipeline, such as the debug flag.

## Description

### The application as a registry

Before the serving phase, the application object collects all capabilities of your program. It keeps the route table, the view functions, the error handlers, and the [hooks](../../terms/hook/README.md). Each hook and each error handler has a scope: the full application or one blueprint.

The setup phase closes after the first request. If code tries to register a new route or hook after that time, Flask stops it with an error. Thus every request sees the same routes, hooks, and error handlers.

Python web servers call applications through the standard WSGI interface. The application object is callable through this interface. The call goes to an inner entry point, and this entry point runs the request. Middleware can wrap the inner entry point. Then your original application object stays available with all its methods.

### How the parts work together

Each request goes through the same main flow. The request pipeline controls the flow. It gives a return value to the request and response objects, and it sends each exception to error handling. Error handling gives a return value back, and the same response step uses it.

```mermaid
sequenceDiagram
    participant Server as Web server
    participant Pipe as Request pipeline
    participant View as View function
    participant Err as Error handling
    participant Resp as Response step
    Server->>Pipe: Give the raw request
    Pipe->>Pipe: Push the context and run the before-request hooks
    Pipe->>View: Call the view function
    alt No exception
        View-->>Resp: Return value
    else Exception
        View-->>Err: Exception
        Err-->>Resp: Return value of the error handler
    end
    Resp-->>Pipe: Response object
    Pipe->>Pipe: Run the after-request hooks and save the session
    Pipe-->>Server: Return the response
    Pipe->>Pipe: Pop the context and run the teardown hooks
```

The cleanup at the end always runs. A request can end with a success, a handled error, or an unhandled failure. In each case, Flask pops the context, and the teardown hooks run.

### The parts

**Request Pipeline.** The request pipeline is the fixed sequence of steps for one request. It pushes the context, runs the before-request hooks, calls the view function, runs the after-request hooks, and pops the context. It also defines the order of the hooks between the application and its blueprints. See [Request Pipeline](./request-pipeline/README.md).

**Request and Response Objects.** A view function can return many forms of value. A normalization step changes each form into one response object. The request object gives the request data and applies the size limits from the configuration. See [Request and Response Objects](./request-and-response-objects/README.md).

**Error Handling.** If a hook or a view function raises an exception, Flask looks for an error handler. If no handler exists, Flask either raises the exception again for the debugger or makes an "internal server error" response. See [Error Handling](./error-handling/README.md).

### Other entry points

The application object also gives these entry points:

- A development server. Flask starts it for local tests.
- A test client. The test client sends requests through the full request pipeline without a network.
- The template engine. View functions use it to make HTML pages.
- Support for asynchronous functions. Flask runs each asynchronous view function or hook to completion inside the synchronous request pipeline.

## Conclusion

One object is a registry in the setup phase and a request processor in the serving phase. Each request goes through the same ordered steps, and the cleanup always runs. Start with [Request Pipeline](./request-pipeline/README.md) for the exact steps. Then read [Request and Response Objects](./request-and-response-objects/README.md) and [Error Handling](./error-handling/README.md). Go to [Routing and URL Building](../routing-and-url-building/README.md) to see how Flask selects the view function.
