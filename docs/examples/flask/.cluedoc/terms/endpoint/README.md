---
title: Endpoint
aliases: [endpoint name]
sources:
  - src/flask/sansio/app.py
  - src/flask/sansio/scaffold.py
  - src/flask/sansio/blueprints.py
  - src/flask/app.py
---

```mermaid
flowchart LR
    R1["URL rule /"] --> EP["Endpoint: index"]
    R2["URL rule /home"] --> EP
    EP --> VF["View function"]
    EP --> B["URL building: endpoint and values to URL"]
```

## Abstract

An endpoint is the name of a destination in the route table, and it connects one or more URL rules to one view function.

## Introduction

Readers often mix up three things: the URL rule, the endpoint, and the view function. Routing, URL building, and blueprints all depend on the endpoint. Thus a reader must know which of the three a sentence means. People also say "endpoint name". In web APIs, "endpoint" often means a URL. In Flask, it means only the name.

## Related Work

- Parent: [Terms](../README.md) — This index lists all terms.
- [Routing and URL Building](../../features/routing-and-url-building/README.md) — This paper describes how the endpoint connects matching and URL building.
- [Route Registration](../../features/routing-and-url-building/route-registration/README.md) — This paper describes how a view function gets its endpoint.
- [Request Matching](../../features/routing-and-url-building/request-matching/README.md) — This paper describes how a match gives an endpoint.
- [URL Building](../../features/routing-and-url-building/url-building/README.md) — This paper describes how Flask builds a URL from an endpoint.
- [Prefixes and Nesting](../../features/blueprints/prefixes-and-nesting/README.md) — This paper describes how a blueprint adds its name to the start of each endpoint.
- [Request Pipeline](../../features/application-and-request-lifecycle/request-pipeline/README.md) — This paper shows where Flask calls the view function of the matched endpoint.

## Description

**Three things that are easy to confuse.** The table compares them.

| Thing | What it is | Example |
|---|---|---|
| URL rule | A pattern for paths, with variable parts and allowed methods | The path "/user/" with a user name after it |
| Endpoint | The name that the route table gives to the destination | "profile", or "admin.profile" in a blueprint |
| View function | The function that makes the response | The function that shows a profile page |

**Properties.**

- By default, the endpoint is the name of the view function.
- An endpoint points to exactly one view function. If a different view function tries to use the same endpoint, Flask raises an error.
- Many URL rules can point to the same endpoint.
- In a blueprint, Flask adds the blueprint name and a dot to the start of each endpoint. Thus an endpoint cannot contain a dot in a blueprint.
- URL building starts from an endpoint, not from a path. If an endpoint starts with a dot, it is relative to the blueprint of the current request.

**Why it matters.** Because links use the endpoint, you can change a URL rule, and all built links change with it. Also, a blueprint can mount the same view functions under a different URL prefix, and the links stay correct.

## Conclusion

The endpoint is a stable name between the URL and the code: URL rules point to it, and it points to one view function.
