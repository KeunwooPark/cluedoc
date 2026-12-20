---
title: Sessions and Secure Cookies
sources:
  - src/flask/sessions.py
  - src/flask/json/tag.py
  - src/flask/ctx.py
  - src/flask/app.py
  - src/flask/globals.py
---

```mermaid
flowchart LR
    COOKIE["Session cookie in the request"] --> OPEN["Session Open"]
    OPEN --> SESS["Session"]
    SESS --> CODE["Your code reads and writes it"]
    CODE --> SAVE["Session Save"]
    SAVE --> NEW["Session cookie in the response"]
    FMT["Signed Cookie Format"] -. "verifies and reads" .-> OPEN
    FMT -. "serializes and signs" .-> SAVE
```

## Abstract

A session lets an application keep a small quantity of data about a visitor between requests. By default, Flask keeps no session data on the server. It puts the session data into a signed cookie in the browser of the visitor. This feature has three parts. Session open loads the session from the cookie of a request. Session save writes a new cookie onto the response when necessary. The signed cookie format defines how Flask serializes and signs the data.

## Introduction

HTTP is stateless, because each request has no memory of the previous request. Sessions give continuity across requests. Examples are the identity of a user after login and a short message for the next page.

Each framework must decide where to keep the session data. Storage on the server is one option, but it needs a shared store and cleanup. The default of Flask is the opposite: Flask keeps the data with the client and protects it with a signature. The browser can read the data but cannot change it. Thus a session must hold identifiers and small flags, not secrets or large data.

## Related Work

- Parent: [Flask](../../README.md) — This paper gives the overview of the project.
- Child: [Session Open](./session-open/README.md) — This paper describes how Flask loads the session and what occurs with a bad cookie.
- Child: [Session Save](./session-save/README.md) — This paper describes when Flask sets or deletes the cookie, and the attributes of the cookie.
- Child: [Signed Cookie Format](./signed-cookie-format/README.md) — This paper describes the signature, the change of the secret key, and the serialization.
- [The Context System](../the-context-system/README.md) — This paper describes the push that opens the session, and how your code gets the session.
- [Application and Request Lifecycle](../application-and-request-lifecycle/README.md) — This paper shows when Flask opens the session and when it saves the session.
- [Configuration](../configuration/README.md) — This paper describes the settings for the secret key, the cookie, and the session lifetime.

## Description

### The session as a dictionary

For your code, the session is a mapping that it reads through a [context proxy](../../terms/context-proxy/README.md). You read values from it and write values to it. The session has two flags that the other parts use:

- The modified flag becomes true when your code changes the session.
- The accessed flag becomes true when your code gets the session through the [request context](../../terms/context/request-context/README.md).

A session can also be permanent. A permanent session keeps its cookie after the browser closes, until the session lifetime ends.

### How the parts work together

The session interface is the part of Flask that opens and saves sessions. It has two main operations, and the request pipeline calls them at fixed points.

```mermaid
sequenceDiagram
    participant Ctx as Request context
    participant SI as Session interface
    participant View as View function
    participant Resp as Response
    Ctx->>SI: Open the session at the push
    SI-->>Ctx: Session from the signed cookie
    View->>Ctx: Read or write the session
    Note over Ctx: Set the accessed flag and the modified flag
    Ctx->>SI: Save the session after the after-request hooks
    SI->>Resp: Set or delete the cookie
```

The signed cookie interface is only the default. An application can set its own session interface, for example one with a store on the server. The view functions do not change, because the session still acts as a mapping. Many requests with the same session can run at the same time. Thus a custom session interface must control concurrent access to its store, if necessary.

### The parts

**Session Open.** Flask opens the session when it pushes the request context, before the route match. A bad cookie does not cause an error: the visitor gets an empty session. If the application has no secret key, Flask uses a null session that refuses writes. See [Session Open](./session-open/README.md).

**Session Save.** After the after-request [hooks](../../terms/hook/README.md), Flask decides if it sets a new cookie, deletes the cookie, or does nothing. It also tells caches that the response depends on the cookie. See [Session Save](./session-save/README.md).

**Signed Cookie Format.** Flask serializes the session data with a tagged JSON format and signs it with the secret key. A list of fallback keys lets you change the secret key without a loss of the old sessions. See [Signed Cookie Format](./signed-cookie-format/README.md).

## Conclusion

Sessions give a memory to stateless requests. Flask opens the session at the start of a request, saves it at the end, and keeps it in a signed cookie between requests. Start with [Session Open](./session-open/README.md), then read [Session Save](./session-save/README.md). Read [Signed Cookie Format](./signed-cookie-format/README.md) to understand what the cookie holds.
