---
title: Built-in Settings
sources:
  - src/flask/app.py
  - src/flask/sansio/app.py
  - src/flask/config.py
  - src/flask/helpers.py
---

```mermaid
flowchart TD
    DEF["Default values"] --> STORE[("Configuration store")]
    ENV["Environment variable for debug mode"] -->|"debug flag"| STORE
    STORE <-->|"read and write"| ATTR["Attributes of the application object"]
    STORE --> GROUPS["Groups: debug and errors, sessions, URLs, request limits, other"]
```

## Abstract

The built-in settings are the settings that Flask itself reads. Flask puts a default value for each of them into the configuration store when it makes the application. The debug flag takes its default value from an environment variable. Some settings are also attributes of the application object, and these attributes read from and write to the store.

## Introduction

Many features of Flask change their behavior from a setting. The session needs a secret key, URL building needs a server name, and the error path needs the debug flag. These settings are spread across the features. This paper collects them in one place, with their default values.

## Related Work

- Parent: [Configuration](../README.md) — This paper shows how the built-in settings work with the load sources and the instance folder.
- [Load Sources](../load-sources/README.md) — This paper describes how you replace the default values.
- [Error Handling](../../application-and-request-lifecycle/error-handling/README.md) — This paper describes the settings for exception propagation and the trap settings.
- [Session Save](../../sessions-and-secure-cookies/session-save/README.md) — This paper describes the cookie settings.
- [URL Building](../../routing-and-url-building/url-building/README.md) — This paper describes the settings for URLs outside a request.
- [Request and Response Objects](../../application-and-request-lifecycle/request-and-response-objects/README.md) — This paper describes the limits on request data.

## Description

### Debug and errors

| Setting | Purpose | Default value |
|---|---|---|
| Debug flag | Turns on debug behavior | From an environment variable, else off |
| Test flag | Turns on test behavior | Off |
| Exception propagation | Raises unhandled exceptions again, for the debugger | Not set, thus on in debug mode and test mode |
| Trap HTTP exceptions | Sends all HTTP errors to the debugger | Off |
| Trap bad request errors | Sends bad request errors to the debugger | Not set, thus on for missing form keys in debug mode |

Flask reads the environment variable for debug mode when it makes the application. The values "0", "false", and "no" mean off.

### Sessions

| Setting | Purpose | Default value |
|---|---|---|
| Secret key | Signs the session cookie | Not set |
| Fallback keys | Verify cookies that old keys signed | Not set |
| Session lifetime | Limits the age of a session cookie | 31 days |
| Refresh each request | Sets a new cookie for each permanent session | On |
| Cookie name, domain, path, and flags | Set the attributes of the session cookie | See [Session Save](../../sessions-and-secure-cookies/session-save/README.md) |

### URLs

| Setting | Purpose | Default value |
|---|---|---|
| Server name | Lets Flask build URLs outside a request | Not set |
| Application root | Gives the base path of the application | "/" |
| Preferred URL scheme | Gives the scheme of absolute URLs outside a request | "http" |
| Trusted hosts | Limits the accepted host names | Not set |
| Automatic OPTIONS | Adds the OPTIONS method to each URL rule | On |

### Request limits and other settings

| Setting | Purpose | Default value |
|---|---|---|
| Maximum content length | Limits the size of the request body | Not set |
| Maximum form memory size | Limits the size of form fields in memory | 500,000 bytes |
| Maximum form parts | Limits the number of fields in a multipart form | 1,000 |
| Maximum cookie size | Gives the size after which Flask warns about a cookie | 4,093 bytes |
| Maximum age of sent files | Sets the cache time of static files | Not set |
| Template reload | Reloads changed templates | Not set, thus on in debug mode |
| Explain template loading | Logs how Flask finds each template | Off |
| Send files through the server | Lets the web server send files | Off |

### Attributes of the application object

Some settings are also attributes of the application object: the debug flag, the test flag, the secret key, and the session lifetime. An attribute reads from the store and writes to the store. Thus the attribute and the setting always have the same value.

```mermaid
flowchart LR
    A["Set the secret key attribute"] --> S[("Store: secret key")]
    S --> B["Read the secret key setting"]
```

The session lifetime attribute also accepts a whole number of seconds. It changes the number into a duration. The debug attribute also changes the template reload, if that setting is not set.

Set the debug flag before the application starts. If you change it later, some parts do not see the change. Do not turn on debug mode in production. The interactive debugger lets a user of the page run code on the server.

## Conclusion

Flask reads a fixed set of settings, and each one has a default value in the store. Most defaults are safe for development, but you must set the secret key for sessions. Read [Load Sources](../load-sources/README.md) to replace the default values.
