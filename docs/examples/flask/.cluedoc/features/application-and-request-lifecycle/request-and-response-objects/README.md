---
title: Request and Response Objects
sources:
  - src/flask/app.py
  - src/flask/wrappers.py
  - src/flask/helpers.py
---

```mermaid
flowchart LR
    RAW["Raw request"] --> REQ["Request object"]
    REQ -->|"form, query, JSON data"| VIEW["View function"]
    VIEW --> RV["Return value"]
    RV --> NORM{"Normalization step"}
    NORM --> RESP["Response object"]
    RESP --> OUT["Status, headers, and body"]
```

## Abstract

The request object and the response object carry the data of one request in and out of your code. The request object gives the request data and applies size limits from the configuration. The response object holds the status, the headers, and the body. A normalization step changes the return value of a view function into a response object. Thus a view function can return the simplest value for its task.

## Introduction

A web server gives a request as a set of environment values. It expects a status, a list of headers, and a body of bytes. Neither form is easy to use in a view function. The request and response objects change these low-level forms into objects with simple helpers.

The normalization step is the main rule of this paper. A view function can return a string, a dictionary, a tuple, or a response object. The request pipeline always gets one response object back.

## Related Work

- Parent: [Application and Request Lifecycle](../README.md) — This paper shows where the response step occurs in a request.
- [Request Pipeline](../request-pipeline/README.md) — This paper gives the step that calls the normalization step.
- [Error Handling](../error-handling/README.md) — This paper describes error handlers, whose return values go through the same normalization step.
- [Built-in Settings](../../configuration/built-in-settings/README.md) — This paper lists the settings for the size limits of a request.

## Description

### Return values

The normalization step accepts these forms of return value:

| Return value | Result |
|---|---|
| A string or bytes | A response with that body |
| A dictionary or a list | A JSON response |
| A generator or an iterator | A streamed response |
| A tuple | A body with a status, headers, or both |
| A response object of Flask | Flask uses it without change |
| A response object of another class | Flask changes it into a response object of Flask |
| A WSGI callable | Flask calls it and makes a response from the result |

The default response has the HTML media type. A JSON response gets the JSON media type.

### Tuples

A tuple adds a status, headers, or both to a body. The body can be any other form in the table. Flask accepts three forms of tuple:

- A body, a status, and headers.
- A body and a status.
- A body and headers. If the second item is a dictionary, a list, a tuple, or a header object, Flask uses it as headers.

A status from the tuple replaces the status of the body. Headers from the tuple add to the headers of the body.

```mermaid
flowchart TD
    T{"Tuple with how many items?"}
    T -->|"3"| A["Body, status, headers"]
    T -->|"2"| S{"Is the second item headers?"}
    S -->|"yes"| B["Body, headers"]
    S -->|"no"| C["Body, status"]
    T -->|"other"| E["Error"]
```

### Request data and limits

The request object gives form data, query parameters, files, cookies, and JSON data. It also applies three limits from the configuration:

- The maximum content length limits the size of the request body.
- The maximum form memory size limits the size of each form field that is not a file.
- The maximum number of form parts limits the number of fields in a multipart form.

If a request is larger than a limit, Flask raises a "content too large" error. A view function can set a different limit on one request. If the JSON data of a request is not valid, Flask raises a "bad request" error. In debug mode, the error shows the cause.

### Failure cases

The normalization step stops with a type error in these cases:

- The view function returns nothing, or it ends without a return statement.
- The return value is a tuple with a number of items other than two or three.
- The return value is of a type that the table does not show.

These errors tell the author which form is correct. They go to the error path of the request pipeline in the same way as other exceptions.

## Conclusion

A view function returns a simple value, and the normalization step makes the response object from it. The request object applies the size limits before your code reads the data. Read [Error Handling](../error-handling/README.md) to see how an error handler makes a response. Go back to [Application and Request Lifecycle](../README.md) for the full flow.
