---
title: Prefixes and Nesting
sources:
  - src/flask/sansio/blueprints.py
---

```mermaid
flowchart LR
    ROOT["Application"] --> ADMIN["admin blueprint, prefix /admin"]
    ROOT --> API["api blueprint, prefix /api"]
    API --> V1["v1 blueprint, prefix /v1"]
    API --> V2["v2 blueprint, prefix /v2"]
    ADMIN --> AE["Endpoint admin.index at /admin/"]
    V1 --> VE["Endpoint api.v1.users at /api/v1/users"]
```

## Abstract

Each registration of a blueprint gives it a place in the application. The URL prefix puts the routes of the blueprint under a path. The registered name becomes a prefix of each [endpoint](../../../terms/endpoint/README.md) of the blueprint. You can register one blueprint many times under different names. You can also register a blueprint on another blueprint, and then the prefixes and the names join together.

## Introduction

Two modules often have view functions with the same name, such as an index page. Two versions of an API often have the same routes under different paths. A flat route table cannot keep these apart. Prefixes and nesting solve this problem. Each blueprint gets its own part of the URL space and its own part of the endpoint names.

## Related Work

- Parent: [Blueprints](../README.md) — This paper shows how prefixes and nesting work with deferred registration and scope.
- [Deferred Registration](../deferred-registration/README.md) — This paper describes the setup state that carries the prefix and the name.
- [Blueprint Scope](../blueprint-scope/README.md) — This paper describes how the chain of nested blueprints decides which hooks run.
- [Route Registration](../../routing-and-url-building/route-registration/README.md) — This paper describes the endpoint of a route before the blueprint adds its name.
- [URL Building](../../routing-and-url-building/url-building/README.md) — This paper describes how a short endpoint that starts with a dot uses the current blueprint.

## Description

### URL prefixes

At registration, a blueprint can get a URL prefix. Flask joins the prefix and each URL rule of the blueprint with one slash between them. The registration call can give the prefix. If it does not, Flask uses the prefix on the blueprint. A blueprint can also have a subdomain in the same way.

### Endpoint names

Flask adds the registered name and a dot to the start of each endpoint of the blueprint. Thus two blueprints can each have a view function with the same name. For this reason, these names cannot contain a dot:

- The name of a blueprint.
- An endpoint that you give on a blueprint.
- The name of a view function on a blueprint.

In a request to a blueprint route, code can use a short endpoint that starts with a dot. Then Flask adds the name of the current blueprint.

### Multiple registrations

You can register one blueprint more than one time in one application. Each registration must have a unique name. The registration call can give a new name. If the name is already in use, Flask raises an error. Flask runs the once-only steps only at the first registration of the blueprint.

| Registration | Name | URL prefix | Example endpoint |
|---|---|---|---|
| First | shop | /shop | shop.index |
| Second, with a new name | outlet | /outlet | outlet.index |
| Second, without a new name | shop | /outlet | Error: the name is in use |

### Nested blueprints

You can register a blueprint on another blueprint. When Flask registers the parent blueprint, it also registers each child blueprint. The child gets these values from the parent:

- The URL prefix of the parent comes before the URL prefix of the child.
- The subdomain of the child comes before the subdomain of the parent.
- The name of the parent and a dot come before the name of the child.

```mermaid
flowchart TD
    P["Parent: name api, prefix /api"] --> C["Child: name v1, prefix /v1"]
    C --> R["Registered name api.v1, prefix /api/v1"]
    R --> E["Endpoint api.v1.users"]
```

Because the full name includes the parent, two different blueprints with the same name can be nested at different places.

### Failure cases

Prefixes and nesting stop with an error in these cases:

- The name of a blueprint is empty or contains a dot.
- An endpoint or a view function name on a blueprint contains a dot.
- Two registrations use the same full name.

## Conclusion

The URL prefix gives a blueprint its part of the URL space. The registered name gives it its part of the endpoint names. Nesting joins both. Read [Blueprint Scope](../blueprint-scope/README.md) to see how the chain of names decides which hooks run for a request.
