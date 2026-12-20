---
title: Deferred Registration
sources:
  - src/flask/sansio/blueprints.py
  - src/flask/blueprints.py
---

```mermaid
flowchart TD
    subgraph BP ["Blueprint before registration"]
        R["Routes and items for the full application"] -->|"record"| DEF[("Deferred steps")]
        H["Hooks and error handlers for the blueprint"] -->|"store"| TBL[("Tables of the blueprint")]
    end
    REG["Register the blueprint"] --> STATE["Make the setup state"]
    STATE --> STATIC["Add the static route, if a static folder exists"]
    STATIC --> MERGE["Merge the tables under the blueprint name"]
    TBL --> MERGE
    MERGE --> RUN["Run each deferred step with the setup state"]
    DEF --> RUN
    RUN --> CLI["Add the commands of the blueprint"]
    CLI --> NEST["Register the nested blueprints"]
```

## Abstract

Deferred registration is how a blueprint keeps its setup until you register it on an application. A blueprint stores its setup data in two ways: as deferred steps and as tables. At registration, Flask makes a setup state, merges the tables into the application, and runs each deferred step with the setup state. After the first registration, the setup of the blueprint is closed.

## Introduction

A blueprint does not know its application, its URL prefix, or its final name when you write it. Thus it cannot add a URL rule to a route table at once. It records the setup call instead. The recorded call runs later, when all the missing information is available.

This paper gives the steps of a registration and the rules that keep each registration the same.

## Related Work

- Parent: [Blueprints](../README.md) — This paper shows how deferred registration works with prefixes and scope.
- [Prefixes and Nesting](../prefixes-and-nesting/README.md) — This paper describes the URL prefix and the name that the setup state holds.
- [Blueprint Scope](../blueprint-scope/README.md) — This paper describes how the merged tables apply to requests.
- [Route Registration](../../routing-and-url-building/route-registration/README.md) — This paper describes the route registration that each deferred step does on the application.

## Description

### Two kinds of setup data

A blueprint keeps its setup data in two ways:

- **Deferred steps.** Routes and items for the full application become deferred steps. A deferred step is a small function that runs at registration.
- **Tables.** [Hooks](../../../terms/hook/README.md), error handlers, URL value preprocessors, URL default functions, and template context processors for the blueprint stay in tables on the blueprint.

At registration, Flask merges the tables into the tables of the application. It puts each item under the registered name of the blueprint. Thus the application knows which blueprint owns each hook.

### The setup state

At registration, Flask makes a setup state and gives it to each deferred step. The setup state holds:

- The target application.
- The URL prefix and the subdomain.
- The registered name and the name prefix of a parent blueprint.
- The URL default values.
- A flag that tells if this is the first registration of the blueprint on the application.

The values from the registration call have priority over the values on the blueprint. A once-only step runs only when the flag for the first registration is set. A blueprint uses once-only steps for items that apply to the full application, such as template filters.

### The steps of a registration

Flask registers a blueprint in this order:

1. It checks that the name is free, and it makes the setup state.
2. If the blueprint has a static folder, it adds a static route.
3. It merges the tables of the blueprint into the application.
4. It runs each deferred step with the setup state.
5. It adds the commands of the blueprint to the command-line tool.
6. It registers each nested blueprint.

By default, the commands of a blueprint go into a group with the name of the blueprint. The registration can give a different group name, or no group.

### The setup closes after registration

After the first registration, the setup of a blueprint is closed. This rule makes sure that all registrations of a blueprint get the same setup.

```mermaid
stateDiagram-v2
    [*] --> Open
    Open --> Open: register routes and hooks
    Open --> Closed: first registration
    Closed --> Closed: more registrations
    Closed --> Error: register a route or a hook
```

### Failure cases

Deferred registration stops with an error in these cases:

- Code adds a route or a hook to a blueprint after its first registration.
- Code registers a blueprint on itself.
- The registered name is already in use on the application.

## Conclusion

A blueprint records routes as deferred steps and keeps hooks in tables. Registration merges the tables and runs the steps with a setup state. After the first registration, the setup is closed. Read [Prefixes and Nesting](../prefixes-and-nesting/README.md) to see how the setup state changes the URL rules and the names.
