---
title: Blueprints
sources:
  - src/flask/blueprints.py
  - src/flask/sansio/blueprints.py
  - src/flask/sansio/scaffold.py
  - src/flask/sansio/app.py
  - src/flask/templating.py
---

```mermaid
flowchart LR
    BP["Blueprint"] -->|"records its setup"| DR["Deferred Registration"]
    DR -->|"applies the setup"| APP["Application"]
    DR --> PN["Prefixes and Nesting"]
    PN -->|"URL prefix and name prefix"| APP
    APP --> SC["Blueprint Scope"]
    SC -->|"hooks and error handlers for its own routes"| REQ["Request"]
```

## Abstract

A blueprint is a module that holds one part of an application. It has the same setup methods as the application, for routes, [hooks](../../terms/hook/README.md), error handlers, templates, and static files. But a blueprint cannot serve requests alone. This feature has three parts. Deferred registration keeps the setup of a blueprint until you register it on an application. Prefixes and nesting give each registration its URL prefix and its name. Blueprint scope decides which requests the hooks and error handlers of a blueprint apply to.

## Introduction

A flat application becomes difficult to manage when it grows. You often want to put related pages and behavior into one unit, such as an admin area or one version of an API. Then you can develop, use again, and mount each unit independently. Flask does this with blueprints.

The central idea is late binding. A blueprint accepts the same setup calls as the application, but it does not apply them immediately. When you register the blueprint, the application gives the missing information: the target application, the URL prefix, and the registered name. Because of this late binding, you can use one blueprint in many applications or many times in one application.

## Related Work

- Parent: [Flask](../../README.md) — This paper gives the overview of the project.
- Child: [Deferred Registration](./deferred-registration/README.md) — This paper describes how a blueprint records its setup and applies it at registration.
- Child: [Prefixes and Nesting](./prefixes-and-nesting/README.md) — This paper describes URL prefixes, names, multiple registrations, and nested blueprints.
- Child: [Blueprint Scope](./blueprint-scope/README.md) — This paper describes which requests the hooks, error handlers, templates, and static files of a blueprint apply to.
- [Routing and URL Building](../routing-and-url-building/README.md) — This paper describes the route table that receives the URL rules of a blueprint.
- [Application and Request Lifecycle](../application-and-request-lifecycle/README.md) — This paper describes the request pipeline that runs the hooks of a blueprint.
- [Configuration](../configuration/README.md) — This paper describes the one configuration store that all blueprints of an application share.

## Description

### What a blueprint holds

You can register on a blueprint almost all items that you can register on an application:

- Routes and view functions.
- Hooks, error handlers, URL value preprocessors, and URL default functions.
- Template filters, template tests, template globals, and template context processors.
- A static folder, a template folder, and commands for the command-line tool.

The difference is the time when Flask applies them. On an application, Flask applies an item at once. On a blueprint, Flask applies it when you register the blueprint.

### How the parts work together

Registration connects the three parts. Deferred registration supplies the recorded setup. Prefixes and nesting supply the URL prefix and the name for this registration. After registration, blueprint scope applies to each request.

```mermaid
sequenceDiagram
    participant Author
    participant BP as Blueprint
    participant App as Application
    participant Req as Request
    Author->>BP: Register routes and hooks
    BP->>BP: Record the setup
    Author->>App: Register the blueprint with a URL prefix
    App->>BP: Start the registration with the prefix and the name
    BP->>App: Add the URL rules under the prefix and the name
    BP->>App: Merge the hooks under the name
    Req->>App: Request to a route of the blueprint
    App->>Req: Run the application hooks and the blueprint hooks
```

### The parts

**Deferred Registration.** A blueprint records its routes as deferred steps and keeps its hooks in its own tables. At registration, Flask runs the steps and merges the tables into the application. After the first registration, the setup of the blueprint is closed. See [Deferred Registration](./deferred-registration/README.md).

**Prefixes and Nesting.** A registration can give a URL prefix and a subdomain. Flask adds the blueprint name to the start of each [endpoint](../../terms/endpoint/README.md) of the blueprint. You can register one blueprint many times under different names, and you can register a blueprint on another blueprint. See [Prefixes and Nesting](./prefixes-and-nesting/README.md).

**Blueprint Scope.** By default, a hook or an error handler on a blueprint applies only to requests to the routes of that blueprint. A second form of each setup method applies to all requests. The static files and the templates of a blueprint have a lower priority than those of the application. See [Blueprint Scope](./blueprint-scope/README.md).

## Conclusion

Blueprints let an application grow from modules. A blueprint records its setup, and registration applies it with a URL prefix and a name. Start with [Deferred Registration](./deferred-registration/README.md). Then read [Prefixes and Nesting](./prefixes-and-nesting/README.md) and [Blueprint Scope](./blueprint-scope/README.md). See the [project overview](../../README.md) to learn how blueprints fit with the other features of Flask.
