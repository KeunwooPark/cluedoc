---
title: URL Building
sources:
  - src/flask/app.py
  - src/flask/sansio/app.py
  - src/flask/helpers.py
---

```mermaid
flowchart TD
    NAME["Endpoint and values"] --> DOT{"Starts with a dot?"}
    DOT -->|"yes"| BPN["Add the name of the current blueprint"]
    DOT -->|"no"| DEF
    BPN --> DEF["Run the URL default functions"]
    DEF --> BLD["Build with the route table"]
    BLD --> OK{"Build succeeds?"}
    OK -->|"yes"| URL["URL, with an optional anchor"]
    OK -->|"no"| BEH["URL build error handlers"]
    BEH -->|"a handler returns a URL"| URL
    BEH -->|"no handler returns a URL"| ERR["Build error"]
```

## Abstract

URL building makes a URL from an [endpoint](../../../terms/endpoint/README.md) and a set of values. It is the opposite of request matching, and it uses the same route table. Flask escapes each value correctly and adds unknown values to the query string. The active [context](../../../terms/context/README.md) decides if the URL is a path only or an absolute URL.

## Introduction

A page often contains links to other pages of the application. If each link is a fixed string, a change to a URL rule breaks the links. URL building solves this problem. Your code names the destination by its endpoint, and Flask makes the current URL for it.

URL building also works outside a request, for example in a command that sends an email. There, Flask needs the settings for the host and the scheme, because no request gives them.

## Related Work

- Parent: [Routing and URL Building](../README.md) — This paper shows how URL building uses the shared route table.
- [Route Registration](../route-registration/README.md) — This paper describes the endpoints that URL building starts from.
- [Request Matching](../request-matching/README.md) — This paper describes the opposite direction, from a URL to an endpoint.
- [Prefixes and Nesting](../../blueprints/prefixes-and-nesting/README.md) — This paper describes the blueprint names that are part of an endpoint.
- [Built-in Settings](../../configuration/built-in-settings/README.md) — This paper lists the server name, the application root, and the preferred URL scheme.
- [Application Context](../../../terms/context/application-context/README.md) — This entry describes the context in which Flask builds absolute URLs.

## Description

### The build steps

Flask builds a URL in these steps:

1. If the endpoint starts with a dot, Flask adds the name of the current blueprint before it. If no blueprint handled the current request, Flask removes the dot.
2. Flask runs the URL default functions of the application. Then it runs the URL default functions of each blueprint whose name is part of the endpoint. These functions can add shared values, such as a language code.
3. Flask builds the URL with the route table. If a value is not part of the URL rule, Flask adds it to the query string.
4. If you give an anchor, Flask escapes it and adds it to the end of the URL.

### Relative and absolute URLs

The default form of the URL depends on the active context.

| Active context | Default URL form | Necessary settings |
|---|---|---|
| [Request context](../../../terms/context/request-context/README.md) | Path only, without the scheme and host | None |
| [Application context](../../../terms/context/application-context/README.md) | Absolute URL, with the scheme and host | Server name, and also the application root and URL scheme if necessary |

In a request, Flask takes the host and the scheme from the request. Outside a request, Flask takes them from the configuration. You can always ask for an absolute URL. If you give a scheme in a request, Flask makes an absolute URL.

```mermaid
flowchart LR
    Q{"Is a request active?"}
    Q -->|"yes"| REL["Path only, from the host of the request"]
    Q -->|"no"| SN{"Is the server name set?"}
    SN -->|"yes"| ABS["Absolute URL from the configuration"]
    SN -->|"no"| E["Error"]
```

### URL build error handlers

If the route table cannot build the URL, Flask calls the URL build error handlers in order. A handler can return a URL, and Flask uses it. If a handler returns nothing or fails with a build error, Flask tries the next handler. If no handler returns a URL, Flask raises the build error.

### Failure cases

URL building stops with an error in these cases:

- No request is active, and the configuration has no server name.
- You give a scheme, but you also ask for a URL without the host. This rule prevents an insecure URL by mistake.
- The endpoint does not exist, or a necessary value is missing, and no URL build error handler returns a URL.

## Conclusion

URL building makes a URL from an endpoint, and thus the links stay correct when a URL rule changes. In a request, it makes a path only. Outside a request, it needs the server name. Read [Prefixes and Nesting](../../blueprints/prefixes-and-nesting/README.md) to see how blueprint names become part of an endpoint.
