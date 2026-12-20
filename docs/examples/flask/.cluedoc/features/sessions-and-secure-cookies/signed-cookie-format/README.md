---
title: Signed Cookie Format
sources:
  - src/flask/sessions.py
  - src/flask/json/tag.py
---

```mermaid
flowchart LR
    DATA["Session data"] --> TAG["Tagged JSON serializer"]
    TAG --> TEXT["Compact JSON text"]
    TEXT --> SIGN["Sign with the current secret key and a time stamp"]
    SIGN --> COOKIE["Cookie value"]
    COOKIE --> VER["Verify with the current key or a fallback key"]
    VER --> UNTAG["Read the JSON and remove the tags"]
    UNTAG --> DATA2["Session data"]
```

## Abstract

The signed cookie format defines what the session cookie holds. Flask serializes the session data to compact JSON text with a tagged serializer. Then it signs the text with the secret key and adds a time stamp. The browser can read the data, but a change to the data makes the signature invalid. A list of fallback keys lets Flask verify cookies that an old key signed.

## Introduction

A cookie holds only text, and the client keeps it. Thus the format must solve two problems. It must change Python values into text and back without a loss. It must also show if someone changed the text. The tagged serializer solves the first problem, and the signature solves the second problem.

The signature does not hide the data. Anyone with the cookie can read the session data. Thus do not put secrets in the session.

## Related Work

- Parent: [Sessions and Secure Cookies](../README.md) — This paper shows how the cookie format works with session open and session save.
- [Session Open](../session-open/README.md) — This paper describes the verification of the signature and the age.
- [Session Save](../session-save/README.md) — This paper describes when Flask makes a new signed cookie.
- [Built-in Settings](../../configuration/built-in-settings/README.md) — This paper lists the secret key and the fallback keys.

## Description

### The signature

Flask signs the cookie with a keyed hash. The key comes from the secret key of the application and a fixed salt for sessions. The signature also covers a time stamp. Session open uses the time stamp to reject a cookie that is older than the session lifetime.

The salt keeps the session signature separate from other signatures that use the same secret key. Thus a value that another part of the application signs is not a valid session cookie.

### Change of the secret key

You can give a list of fallback keys in the configuration. Flask always signs with the current secret key. When Flask verifies a cookie, it also accepts signatures from the fallback keys. Thus old sessions stay valid while you change the secret key.

Change the secret key in these steps:

1. Add the current secret key to the list of fallback keys.
2. Set a new secret key.
3. Wait until the old cookies expire, after one session lifetime.
4. Remove the old key from the list of fallback keys.

```mermaid
sequenceDiagram
    participant Old as Cookie from the old key
    participant New as Cookie from the new key
    participant F as Flask
    Old->>F: Verify
    F->>F: Try the new key, then the fallback keys
    F-->>Old: Valid, with a fallback key
    New->>F: Verify
    F-->>New: Valid, with the current key
    Note over F: A new cookie always uses the new key
```

### Tagged serialization

Plain JSON cannot keep some Python values. The tagged serializer adds a tag to each of these values, so that it can restore them exactly.

| Value | Kept as |
|---|---|
| Tuple | A tagged list |
| Byte string | Tagged base64 text |
| Safe markup string | Tagged HTML text |
| UUID | Tagged hexadecimal text |
| Date and time | Tagged HTTP date text |
| Dictionary whose only key looks like a tag | A tagged dictionary with a changed key |

The serializer checks the tags in a fixed order. You can register your own tag for another type. If a tag key already exists, the registration fails, unless you tell it to replace the tag.

### Failure cases

The format has these rules for failures:

- If the signature is not valid, or no key matches, session open gives an empty session.
- If the time stamp is older than the session lifetime, session open also gives an empty session.
- If the session holds a value that the serializer cannot keep, the session save fails with an error.

## Conclusion

The cookie holds readable data with a signature that the secret key makes. Fallback keys let you change the secret key without a loss of sessions. The tagged serializer keeps tuples, bytes, markup, UUIDs, and dates. Go back to [Sessions and Secure Cookies](../README.md) for the overview.
