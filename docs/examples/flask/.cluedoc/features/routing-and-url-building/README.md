---
title: Routing and URL Building
sources:
  - src/flask/app.py
  - src/flask/sansio/app.py
  - src/flask/sansio/scaffold.py
  - src/flask/ctx.py
  - src/flask/helpers.py
---

```mermaid
flowchart LR
    REG["Route Registration"] -->|"adds URL rules"| TBL[("Route table")]
    TBL --> MATCH["Request Matching"]
    TBL --> BUILD["URL Building"]
    MATCH -->|"URL to endpoint"| VIEW["View function"]
    BUILD -->|"endpoint to URL"| LINK["Link in a page"]
```

## Abstract

Routing connects a URL to the view function that answers it. It has three parts, and all of them use one route table. Route registration adds URL rules to the route table in the setup phase. Request matching finds the [endpoint](../../terms/endpoint/README.md) for the URL of each request. URL building does the opposite: it makes a URL from an endpoint and values.

## Introduction

The web identifies each resource with a URL. The routing layer translates between the URLs of the outside world and the functions of the application. Without routing, each view function must read the raw path itself. Also, each link in a page is a fixed string that can become incorrect.

Routing in Flask has two directions. Matching goes from a URL to code. URL building goes from code to a URL. Both directions use the same route table, thus they always agree.

## Related Work

- Parent: [Flask](../../README.md) — This paper gives the overview of the project.
- Child: [Route Registration](./route-registration/README.md) — This paper describes how a view function gets a URL rule, an endpoint, and a set of methods.
- Child: [Request Matching](./request-matching/README.md) — This paper describes how Flask matches a request and what each result of a match does.
- Child: [URL Building](./url-building/README.md) — This paper describes how Flask builds a URL from an endpoint.
- [Application and Request Lifecycle](../application-and-request-lifecycle/README.md) — This paper shows where matching and dispatch occur in a request.
- [The Context System](../the-context-system/README.md) — This paper describes the context, which holds the route table bound to the current request.
- [Blueprints](../blueprints/README.md) — This paper describes how blueprints add URL rules with a URL prefix and a name prefix.
- [Configuration](../configuration/README.md) — This paper describes the settings for URL building outside a request, such as the server name.

## Description

### The route table and the endpoint

The route table holds all URL rules of the application. Each URL rule points to an endpoint. The endpoint is a stable name for a destination, and the application keeps one view function for each endpoint. Thus the endpoint connects the two directions: a match gives an endpoint, and URL building starts from one.

```mermaid
flowchart LR
    R1["URL rule: /users/ID"] --> E["Endpoint of the user page"]
    R2["URL rule: /u/ID"] --> E
    E --> V["View function"]
    E -. "URL building" .-> R1
```

Because links use the endpoint and not the raw path, you can change a URL rule, and all built links change with it.

### How the parts work together

The three parts work at different times. Route registration works once, in the setup phase. Request matching works at the start of each request. URL building works whenever code needs a link, in a request or outside a request.

```mermaid
sequenceDiagram
    participant Author
    participant Table as Route table
    participant Ctx as Context
    participant View as View function
    Author->>Table: Register a view function for a URL rule
    Note over Table: Setup phase ends
    Ctx->>Table: Bind to the host and path of the request
    Ctx->>Table: Match the path and method
    Table-->>Ctx: Endpoint and URL values
    Ctx->>View: Call the view function with the URL values
    View->>Table: Build a URL for another endpoint
    Table-->>View: URL
```

### The parts

**Route Registration.** Route registration adds a URL rule, an endpoint, and a set of HTTP methods to the route table. It also decides the default endpoint, the default methods, and the automatic OPTIONS method. See [Route Registration](./route-registration/README.md).

**Request Matching.** Request matching runs when Flask pushes the [request context](../../terms/context/request-context/README.md). It gives a match, a "not found" error, a "method not allowed" error, or a redirect. Flask keeps an error until it dispatches the request. See [Request Matching](./request-matching/README.md).

**URL Building.** URL building makes a URL from an endpoint and values. The active [context](../../terms/context/README.md) decides if the URL is relative or absolute. See [URL Building](./url-building/README.md).

## Conclusion

Routing is a two-way map between URLs and code. It uses one route table and stable endpoints for both directions. Start with [Route Registration](./route-registration/README.md), then read [Request Matching](./request-matching/README.md) and [URL Building](./url-building/README.md). Read [Blueprints](../blueprints/README.md) to see how routes from many modules join one route table.
