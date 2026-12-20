---
title: Session Save
sources:
  - src/flask/sessions.py
  - src/flask/app.py
---

```mermaid
flowchart TD
    START["Session at the end of the request"] --> N{"Null session?"}
    N -->|"yes"| SKIP["Do not save"]
    N -->|"no"| A{"Accessed?"}
    A -->|"yes"| V["Add Cookie to the Vary header"]
    A -->|"no"| E
    V --> E{"Empty?"}
    E -->|"yes"| M{"Modified?"}
    M -->|"yes"| DEL["Delete the cookie and update the Vary header"]
    M -->|"no"| DONE["Do nothing more"]
    E -->|"no"| S{"Modified, or permanent with refresh?"}
    S -->|"yes"| WRITE["Sign and set a new cookie, and update the Vary header"]
    S -->|"no"| DONE
```

## Abstract

Session save writes the session back to the browser at the end of a request. Flask does it after the after-request [hooks](../../../terms/hook/README.md) and before it returns the response. The session interface decides to set a new cookie, to delete the cookie, or to do nothing. It also tells caches that the response depends on the cookie. All attributes of the cookie come from the configuration.

## Introduction

A cookie in each response costs bandwidth, and it can break caches. Thus Flask sets the cookie only when it is necessary. The flags of the session tell Flask what your code did with the session. Session save reads these flags and makes the smallest correct change to the response.

## Related Work

- Parent: [Sessions and Secure Cookies](../README.md) — This paper shows how session save works with session open and the cookie format.
- [Session Open](../session-open/README.md) — This paper describes how the session and its flags start.
- [Signed Cookie Format](../signed-cookie-format/README.md) — This paper describes how Flask serializes and signs the data for the new cookie.
- [Request Pipeline](../../application-and-request-lifecycle/request-pipeline/README.md) — This paper shows the session save after the after-request hooks.
- [Built-in Settings](../../configuration/built-in-settings/README.md) — This paper lists the settings of the cookie and the session lifetime.

## Description

### The decision

Flask does not save a null session. For other sessions, the save step does these checks:

- If your code accessed the session, Flask adds "Cookie" to the Vary header. Thus caches keep separate copies for different visitors.
- If the session is empty and your code modified it, Flask deletes the cookie.
- If the session is empty and your code did not modify it, Flask does nothing more.
- If the session has data, Flask sets a new cookie when the session was modified.
- If the session is permanent and the refresh setting is on, Flask also sets a new cookie. This setting is on by default.

Each time Flask sets or deletes the cookie, it also adds "Cookie" to the Vary header.

### The modified flag

The session tracks changes only to its own keys. If a value is a mutable object, such as a list, a change inside that object does not set the modified flag. Then set the modified flag yourself. Otherwise, Flask does not write the change.

### Permanent sessions and the expiration time

A session can be permanent. The permanent mark is part of the session data.

| Session | Expiration of the cookie | When the cookie ends |
|---|---|---|
| Permanent | The current time plus the session lifetime | At the expiration time |
| Not permanent | Not set | When the browser closes |

With the refresh setting on, each response with a permanent session sets a new cookie. Thus the expiration time moves forward with each request.

### Cookie attributes

The session interface takes all attributes of the cookie from the configuration. The table shows the attributes and their default values.

| Attribute | Default value |
|---|---|
| Name | "session" |
| Domain | Not set, thus the browser sends the cookie only to the same host |
| Path | The application root, which is "/" by default |
| HTTP only | On |
| Secure | Off |
| SameSite | Not set |
| Partitioned | Off |

The delete of a cookie uses the same attributes. Thus the browser removes the correct cookie.

```mermaid
sequenceDiagram
    participant Pipe as Request pipeline
    participant SI as Session interface
    participant Resp as Response
    Pipe->>Pipe: Run the after-request hooks
    Pipe->>SI: Save the session
    SI->>Resp: Add Cookie to the Vary header, if accessed
    SI->>Resp: Set or delete the cookie, if necessary
    Pipe->>Pipe: Send the "request finished" signal
```

### Failure cases

Session save has these limits:

- If Flask raises an unhandled exception again, the session save does not run. The changes of that request are lost.
- If code changes the session after the save, the change does not go to the browser. This can occur in a background task or a streamed response.
- A browser refuses a cookie that is too large. Flask warns when a cookie is larger than the maximum cookie size in the configuration.

## Conclusion

Session save sets a cookie only when the session changed or a permanent session needs a refresh. It always tells caches when the response depends on the cookie. Read [Signed Cookie Format](../signed-cookie-format/README.md) to see what the new cookie holds.
