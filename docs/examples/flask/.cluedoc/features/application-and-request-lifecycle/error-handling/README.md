---
title: Error Handling
sources:
  - src/flask/app.py
  - src/flask/sansio/app.py
  - src/flask/sansio/scaffold.py
---

```mermaid
flowchart TD
    EXC["Exception in a hook or a view function"] --> HTTP{"HTTP error?"}
    HTTP -->|"yes"| HFIND["Find a handler by status code, then by class"]
    HTTP -->|"no"| UFIND["Find a handler by class"]
    HFIND -->|"found"| RV["Return value of the handler"]
    HFIND -->|"not found"| HRESP["Use the HTTP error as the response"]
    UFIND -->|"found"| RV
    UFIND -->|"not found"| UNH["Unhandled exception"]
    UNH --> PROP{"Propagate?"}
    PROP -->|"yes"| RAISE["Raise again for the debugger"]
    PROP -->|"no"| ISE["Log it and make an internal server error"]
    RV --> RESP["Make the response"]
    HRESP --> RESP
    ISE --> RESP
```

## Abstract

Error handling decides the response when a [hook](../../../terms/hook/README.md) or a view function raises an exception. Flask looks for a registered error handler for the status code or the class of the exception. If no error handler exists, Flask uses the HTTP error as the response, or it treats the exception as unhandled. An unhandled exception either goes to the debugger or becomes an "internal server error" response.

## Introduction

Errors are a normal part of a web application. A missing page, a bad form, and a failed database call each need a response. Flask lets you register an error handler for a status code or for an exception class. Then your view functions can raise an exception and leave the response to the error handler.

The lookup has a fixed order, because a blueprint and the application can register handlers for the same error. The behavior for an unhandled exception also has fixed rules. These rules are different in development and in production.

## Related Work

- Parent: [Application and Request Lifecycle](../README.md) — This paper shows where error handling fits in a request.
- [Request Pipeline](../request-pipeline/README.md) — This paper gives the steps that can raise an exception, and the cleanup that always runs.
- [Request and Response Objects](../request-and-response-objects/README.md) — This paper describes how the return value of an error handler becomes a response.
- [Blueprint Scope](../../blueprints/blueprint-scope/README.md) — This paper describes error handlers with the scope of one blueprint.
- [Request Matching](../../routing-and-url-building/request-matching/README.md) — This paper describes the routing errors, such as 404 and 405.
- [Built-in Settings](../../configuration/built-in-settings/README.md) — This paper lists the debug flag and the settings for exception propagation.

## Description

### Registration

You register an error handler for an HTTP status code or for an exception class. A handler for a class also handles the subclasses of that class. If you give a status code that is not a known HTTP error, Flask stops with an error. If you give an exception instance instead of a class, Flask also stops with an error.

### The lookup order

Flask looks for an error handler in this order:

1. A blueprint error handler for the status code.
2. An application error handler for the status code.
3. A blueprint error handler for the exception class or a parent class.
4. An application error handler for the exception class or a parent class.

Only an HTTP error has a status code. For another exception, Flask starts at step 3. If the request goes to a nested blueprint, Flask looks at the inner blueprint before the outer blueprint.

### HTTP errors

An HTTP error, such as "not found", is already a valid response. If no error handler exists for it, Flask uses the HTTP error as the response. A routing redirect, such as the redirect to a path with a final slash, does not go to the error handlers.

Two settings can trap HTTP errors. If no error handler exists for a trapped HTTP error, Flask treats it as an unhandled exception, and the debugger shows it:

- The setting to trap HTTP exceptions traps all HTTP errors.
- The setting to trap bad request errors traps the "bad request" errors. If this setting is not set, Flask traps only the errors for a missing form key, and only in debug mode.

### Unhandled exceptions

If no error handler exists for an exception that is not an HTTP error, Flask sends the "request exception" signal. Then it does one of two things:

- If the setting for exception propagation is on, Flask raises the exception again for the debugger. If the setting is not set, it is on in debug mode and in test mode.
- Otherwise, Flask logs the exception and makes an "internal server error" response. An error handler for this status code can change the response. That handler always gets the internal server error, which holds the original exception.

```mermaid
stateDiagram-v2
    [*] --> Raised
    Raised --> Handled: a handler exists
    Raised --> HttpResponse: HTTP error without a handler
    Raised --> Unhandled: no handler
    Unhandled --> Propagated: propagation is on
    Unhandled --> ServerError: propagation is off
    Handled --> [*]
    HttpResponse --> [*]
    ServerError --> [*]
    Propagated --> [*]: teardown hooks still run
```

### Safe mode

For the "internal server error" response, Flask uses a safe mode. If an after-request hook fails in safe mode, Flask logs the error and still returns the response. If Flask raises the exception again, the after-request hooks do not run, but the teardown hooks still run.

## Conclusion

Flask looks for a handler by status code first and by class second, and a blueprint handler comes before an application handler. An unhandled exception goes to the debugger in development and becomes a logged "internal server error" in production. Read [Blueprint Scope](../../blueprints/blueprint-scope/README.md) to learn which blueprint handlers apply to a request. Go back to [Application and Request Lifecycle](../README.md) for the full flow.
