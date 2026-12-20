---
title: Blueprint Scope
sources:
  - src/flask/sansio/blueprints.py
  - src/flask/sansio/app.py
  - src/flask/app.py
  - src/flask/templating.py
---

```mermaid
flowchart TD
    REQ["Request"] --> Q{"Does a blueprint route match?"}
    Q -->|"yes"| BOTH["Application hooks and the hooks of each blueprint in the chain"]
    Q -->|"no"| APPONLY["Application hooks only"]
    BOTH --> ERR["Error handlers: blueprint first, then application"]
    APPONLY --> ERR2["Error handlers: application only"]
```

## Abstract

Blueprint scope decides which requests the [hooks](../../../terms/hook/README.md) and error handlers of a blueprint apply to. By default, they apply only to requests to the routes of that blueprint. A second form of each setup method applies to all requests of the application. Blueprint scope also gives the static files and the templates of a blueprint a lower priority than those of the application.

## Introduction

A module often needs behavior for its own pages only. For example, an admin area checks for an admin login before each request, but the public pages do not. Blueprint scope gives this behavior without a check of the path in each hook. Sometimes a module must also add behavior for the full application, such as a template filter. The second form of the setup methods covers this case.

## Related Work

- Parent: [Blueprints](../README.md) — This paper shows how scope works with deferred registration and prefixes.
- [Deferred Registration](../deferred-registration/README.md) — This paper describes the tables and the once-only steps that realize the two scopes.
- [Prefixes and Nesting](../prefixes-and-nesting/README.md) — This paper describes the chain of nested blueprints of a request.
- [Request Pipeline](../../application-and-request-lifecycle/request-pipeline/README.md) — This paper gives the order of the application hooks and the blueprint hooks.
- [Error Handling](../../application-and-request-lifecycle/error-handling/README.md) — This paper gives the full lookup order of the error handlers.

## Description

### The chain of a request

When a request matches a route of a blueprint, the request knows its blueprint. If the blueprint is nested, the request also knows each parent blueprint. This list is the chain of the request. Flask uses the chain to select the hooks and the error handlers. A request that matches no blueprint route has an empty chain.

### Hooks and error handlers

A hook or an error handler on a blueprint has one of two scopes:

| Item on a blueprint | Scope | How Flask applies it |
|---|---|---|
| Hook or error handler | Requests to the routes of the blueprint | Merge into the tables of the application under the blueprint name |
| Hook or error handler for the full application | All requests | Once-only deferred step |
| URL value preprocessor or URL default function | Requests and URLs of the blueprint | Merge under the blueprint name |
| Template context processor | Templates in requests of the blueprint | Merge under the blueprint name |
| Template filter, test, or global | All templates | Once-only deferred step |

For a request to a blueprint route, Flask runs the application hooks and the hooks of each blueprint in the chain. For error handlers, Flask looks at the blueprints in the chain before the application.

```mermaid
flowchart LR
    subgraph Chain ["Request to /api/v1/users"]
        A["Application"] --> B["api blueprint"] --> C["v1 blueprint"]
    end
    Chain --> H["Before-request hooks of all three run"]
    Chain --> E["Error handler of v1, else api, else the application"]
```

The application teardown hooks exist only on the application. A blueprint cannot have a teardown hook for each context.

### Static files

If a blueprint has a static folder, Flask adds a static route for it at registration. The route uses the URL prefix of the blueprint. If the blueprint has no URL prefix, the static route of the application has priority. Then the static files of the blueprint are not available.

### Templates

A blueprint can have its own template folder. Flask searches the template folder of the application first. Then it searches the template folders of the blueprints. Thus the application can replace a template of a blueprint with a file of the same name.

### Failure cases

Blueprint scope has these limits:

- A request with no matched route, such as a 404 request, has no chain. Thus only application hooks and application error handlers apply to it.
- Two blueprints can have templates with the same name. Then Flask uses the template of the first blueprint that it searches. Put the templates of each blueprint in a subfolder with the name of the blueprint to prevent this.

## Conclusion

A blueprint hook or error handler applies only to the routes of its blueprint, unless you use the form for the full application. The application has priority for static files and templates. Read [Request Pipeline](../../application-and-request-lifecycle/request-pipeline/README.md) for the exact order of the hooks.
