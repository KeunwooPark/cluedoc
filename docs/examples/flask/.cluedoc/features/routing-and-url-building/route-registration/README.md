---
title: Route Registration
sources:
  - src/flask/sansio/app.py
  - src/flask/sansio/scaffold.py
---

```mermaid
flowchart TD
    REG["Register a view function for a URL rule"] --> EP{"Endpoint given?"}
    EP -->|"no"| NAME["Use the name of the view function"]
    EP -->|"yes"| USE["Use the given endpoint"]
    NAME --> M
    USE --> M{"Methods given?"}
    M -->|"no"| GET["GET only"]
    M -->|"yes"| GIVEN["The given methods"]
    GET --> OPT
    GIVEN --> OPT{"Add automatic OPTIONS?"}
    OPT --> TBL[("Route table")]
```

## Abstract

Route registration adds a URL rule to the route table and connects it to a view function. Each URL rule gets an [endpoint](../../../terms/endpoint/README.md) and a set of allowed HTTP methods. A URL rule can have variable parts, and a converter checks and changes the value of each part. Route registration occurs only in the setup phase.

## Introduction

The route table must know three things for each destination. It must know the URL pattern, the HTTP methods that the destination accepts, and the name of the destination. Route registration collects these three things when you register a view function. It also fills in defaults, so that a simple route needs only a URL pattern.

## Related Work

- Parent: [Routing and URL Building](../README.md) — This paper shows how registration, matching, and URL building share the route table.
- [Request Matching](../request-matching/README.md) — This paper describes how Flask uses the registered URL rules for each request.
- [URL Building](../url-building/README.md) — This paper describes how Flask builds a URL from a registered endpoint.
- [Prefixes and Nesting](../../blueprints/prefixes-and-nesting/README.md) — This paper describes how a blueprint changes the URL rule and the endpoint at registration.
- [Built-in Settings](../../configuration/built-in-settings/README.md) — This paper lists the setting for the automatic OPTIONS method.

## Description

### Endpoints

Flask stores each view function under an endpoint. By default, the endpoint is the name of the view function. You can give a different endpoint. Many URL rules can point to the same endpoint.

If a new view function uses an endpoint that already has a different view function, Flask stops with an error. This rule prevents a silent replacement of a view function.

### Methods

Each URL rule has a set of allowed HTTP methods. If you give no methods, the URL rule accepts only GET. A view class can also give its own methods. Flask has a shortcut form for each single method: GET, POST, PUT, PATCH, DELETE, and QUERY.

These rules apply to the methods:

- Give the methods as a list. If you give one string, Flask stops with an error.
- Do not give a list of methods to a shortcut form. Flask stops with an error, because the shortcut form already sets the method.
- Flask changes each method name to capital letters.

### Automatic OPTIONS

By default, Flask adds the OPTIONS method to each URL rule. Then Flask replies to an OPTIONS request with the list of allowed methods, and the view function does not run. Flask decides this in this order:

1. If the registration turns the automatic OPTIONS method on or off, Flask obeys it.
2. If the view function turns it on or off, Flask obeys it.
3. If the methods already include OPTIONS, Flask does not add it.
4. Otherwise, the setting in the configuration decides. It is on by default.

### Variable parts and converters

A URL rule can have variable parts. Flask captures the value of each variable part and gives it to the view function as a parameter. Each variable part can have a converter. A converter checks the segment of the path and changes it into a typed value. The table shows the main built-in converters.

| Converter | Accepts |
|---|---|
| Default | Any text without a slash |
| Whole number | Positive whole numbers |
| Decimal number | Positive decimal numbers |
| Path | Text that can contain slashes |
| UUID | A UUID string |

You can register your own converters on the application. A custom converter can read the session, because Flask opens the session before it matches the request.

```mermaid
flowchart LR
    P["Path /users/42"] --> C["Whole number converter"]
    C --> V["Parameter id = 42"]
    V --> F["View function"]
```

### Failure cases

Route registration stops with an error in these cases:

- Two different view functions use the same endpoint.
- The methods are one string and not a list.
- A shortcut form gets its own list of methods.
- The application already handled its first request. The setup phase is closed.

## Conclusion

Route registration gives each URL rule an endpoint, a set of methods, and optional converters. The defaults make a simple route short: the endpoint is the function name, and the method is GET. Read [Request Matching](../request-matching/README.md) to see how Flask uses these rules for each request.
