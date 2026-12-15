---
title: Terms
---

```mermaid
flowchart TD
    IDX["Terms"] --> CTX["Context"]
    CTX --> AC["Application context"]
    CTX --> RC["Request context"]
    IDX --> CP["Context proxy"]
    IDX --> EP["Endpoint"]
    IDX --> HK["Hook"]
```

## Abstract

This index lists the words that have a specific meaning in Flask. Each entry defines one term. The feature papers use these terms with exactly these meanings, and they link to the entries.

## Introduction

Flask uses some common words with a narrow meaning. For example, "context" is not a general word in Flask. It is the name of one object with a known lifetime. Also, some terms are easy to confuse, such as the application context and the request context. The entries give each term one meaning and compare the terms that readers often mix up.

## Related Work

- Parent: [Flask](../README.md) — This paper gives the overview of the project.
- [Context](./context/README.md) — This entry defines the context and compares its two forms.
- [Context Proxy](./context-proxy/README.md) — This entry defines the objects that give the current values of the active context.
- [Endpoint](./endpoint/README.md) — This entry defines the name that connects a URL rule to a view function.
- [Hook](./hook/README.md) — This entry defines the functions that Flask calls at fixed points of a request.

## Description

The term tree has four top-level entries. One entry has two child entries. The list gives each entry with a one-line definition.

**Context**

- [Context](./context/README.md) — The object that holds the current application and its data for one unit of work.
  - [Application Context](./context/application-context/README.md) — A context that has no request data, for example the context of a command.
  - [Request Context](./context/request-context/README.md) — A context that has request data, for one web request.

**Context Proxy**

- [Context Proxy](./context-proxy/README.md) — An object that looks like a global value but forwards each use to the active context of the current task.

**Endpoint**

- [Endpoint](./endpoint/README.md) — The name of a destination in the route table, which connects URL rules to one view function.

**Hook**

- [Hook](./hook/README.md) — A function that you register, and that Flask calls at a fixed point in the request pipeline or at the end of a context.

```
Question                                         Start at
-----------------------------------------------  -------------------
How does a request context differ from an        Context
application context?
Why can my code use "the request" as a global?   Context Proxy
How do a URL rule, an endpoint, and a view       Endpoint
function differ?
When does each kind of hook run?                 Hook
```

## Conclusion

Use this index when a feature paper uses a term that you do not know. Start with [Context](./context/README.md), because most features of Flask depend on it. Go back to the [project overview](../README.md) for the feature tree.
