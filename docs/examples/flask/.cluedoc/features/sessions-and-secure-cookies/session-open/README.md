---
title: Session Open
sources:
  - src/flask/sessions.py
  - src/flask/ctx.py
---

```mermaid
flowchart TD
    START["Push of the request context"] --> K{"Secret key set?"}
    K -->|"no"| NULL["Null session: reads only"]
    K -->|"yes"| C{"Session cookie in the request?"}
    C -->|"no"| EMPTY["New empty session"]
    C -->|"yes"| S{"Signature valid?"}
    S -->|"no"| EMPTY
    S -->|"yes"| A{"Cookie younger than the session lifetime?"}
    A -->|"no"| EMPTY
    A -->|"yes"| LOAD["Session with the cookie data"]
```

## Abstract

Session open loads the session for a request. Flask does it when it pushes the [request context](../../../terms/context/request-context/README.md), before the route match. The session interface reads the session cookie, verifies its signature and its age, and gives a session with the cookie data. If any check fails, the visitor gets a new empty session. If the application has no secret key, the visitor gets a null session.

## Introduction

The session must be ready before your code runs. Some code runs early, such as a custom URL converter in the route match. Thus Flask opens the session at the push, as the first step after the context becomes active.

A cookie comes from the browser, and Flask cannot trust it. Session open must handle a missing cookie, a changed cookie, and an old cookie without a failure of the request.

## Related Work

- Parent: [Sessions and Secure Cookies](../README.md) — This paper shows how session open works with session save and the cookie format.
- [Session Save](../session-save/README.md) — This paper describes the other end of the session, at the end of the request.
- [Signed Cookie Format](../signed-cookie-format/README.md) — This paper describes the signature and the serialization that session open checks and reads.
- [Context Push and Pop](../../the-context-system/context-push-and-pop/README.md) — This paper describes the push that opens the session.
- [Request Matching](../../routing-and-url-building/request-matching/README.md) — This paper describes the route match that comes after session open.

## Description

### The checks

The session interface does these checks in this order:

1. If the application has no secret key, Flask uses a null session.
2. If the request has no session cookie, Flask uses a new empty session.
3. If the signature is not valid, Flask uses a new empty session.
4. If the cookie is older than the session lifetime, Flask uses a new empty session.
5. Otherwise, Flask loads the cookie data into the session.

The age check always uses the session lifetime, also for a session that is not permanent. The default session lifetime is 31 days.

### The null session

A null session is the result when sessions cannot work. Your code can read a null session, and it is always empty. But each write raises an error. The error message tells you to set the secret key. Flask does not save a null session at the end of the request.

| Situation | Session | Reads | Writes |
|---|---|---|---|
| No secret key | Null session | Empty | Error |
| No cookie, bad cookie, or old cookie | New empty session | Empty | Allowed |
| Valid cookie | Session with the cookie data | Cookie data | Allowed |

### Flags at open

A new session starts with the modified flag off and the accessed flag off. The push opens the session, but it does not set the accessed flag. Only your code sets the accessed flag, when it gets the session through the [context proxy](../../../terms/context-proxy/README.md).

```mermaid
sequenceDiagram
    participant Ctx as Request context
    participant SI as Session interface
    participant Code as Your code
    Ctx->>SI: Open the session
    SI-->>Ctx: Session, flags off
    Code->>Ctx: Get the session
    Ctx-->>Code: Session, accessed flag on
```

### A replaceable open step

A custom session interface can replace the open step. It must return a mapping with the session flags. If it returns nothing, Flask uses a null session. A custom open step can use the request context, because Flask calls it after the context becomes active.

### Failure cases

Session open does not fail the request for a bad cookie. A changed cookie, an old cookie, and a cookie that no current or fallback key signed all give a new empty session. The visitor only loses the session data. A secret key that is missing gives a null session, and the error comes only when your code writes to the session.

## Conclusion

Session open gives every request a session. A bad cookie gives an empty session, and a missing secret key gives a null session that refuses writes. Read [Session Save](../session-save/README.md) to see how Flask writes the session back to the browser.
