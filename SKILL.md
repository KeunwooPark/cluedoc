---
name: cluedoc
description: >-
     Automatically document a codebase as a set of interlinked, visual "papers": one per feature, plus one per project term that the feature papers define and compare. Use proactively after making code changes to keep the docs in .cluedoc/ in sync — updating the papers for features that were added, changed, or removed, and the terms they use — without being asked. Also use when the user explicitly wants to generate or fully re-sync documentation for a repository (monorepo or single-package). Run the `init` command (e.g. "/cluedoc init") to bootstrap a new repository: it writes a shallow starter tree of papers and wires a sync-trigger block into the repo's agent-instructions file. Additionally, whenever the user asks a question about how the system works and .cluedoc/ papers exist, append a short "Reading Guide" to the answer pointing at the most relevant existing papers to read.
license: MIT
metadata:
  author: keunwoo
  version: "0.5.0"
---

# Cluedoc

Cluedoc automatically documents a repository by writing a set of **papers** — one focused document per **feature** of the system. Papers are richly visual and cross-reference each other, so a reader can start anywhere and follow links to the context they need. Next to the feature papers, Cluedoc keeps a smaller set of **term entries**: one per word that has a specific meaning in this project, so every paper names each idea the same way (see *Terms — the Project's Vocabulary*).

Cluedoc has **one mode**, not two. It organizes papers by **capability**, not by code layout — one unified feature tree spans the whole repository regardless of how the code is packaged. This is why the usual "monorepo vs. single-package" distinction never comes up: Cluedoc does not detect or branch on repo shape. A capability that lives in its own package appears as a feature next to the capabilities it builds on, and a `sources` list (see below) can freely point across package boundaries. Whether the repo is one package or twenty, the documentation is the same kind of capability tree.

## Papers Are Features, Organized as a Hierarchy

The unit of documentation is **one feature**. Features form a hierarchy: large features contain smaller sub-features. Cluedoc mirrors this hierarchy in the folder structure — **higher-level features live in higher folders, lower-level (finer-grained) features live deeper**.

**Each level has its own altitude.** A paper explains its subject at one level of detail, and leaves the next level down to its children. A reader goes down the tree to get more detail, never further down one paper.

| Level | Answers | Contains | Leaves to its children |
|---|---|---|---|
| Root paper | What is this system, and what are its main parts? | The purpose, the top-level features, how they work together | How each feature works |
| Parent feature | What are the parts of this feature, and how do they work together? | The responsibility of the feature, its parts, the main flow between them, one short paragraph and a link for each child | The rules, states, limits, and edge cases of each part |
| Leaf feature | How does this one capability behave? | The behavior, the rules, the states, the failure cases | Nothing: below a leaf, the next level is the code, through `sources` |

**When to split (the split rule).** A feature is one paper until one of these triggers fires. Then it becomes a parent, and each sub-capability gets a child paper.
- **Too many topics.** The Description has more than **five** sub-sections (`###` headings).
- **Too long.** The prose (everything except the frontmatter and the visuals) is more than **1,500 words**.
- **A part stands alone.** A sub-section describes a capability that a reader can use or change by itself: it has its own trigger, its own rules, and its own failure cases. Examples: a login view, an upload check, a retry policy.
- **A second altitude.** The paper explains how its parts work together *and* the rules of one part in full.

When a trigger fires, split at once. Do not wait for a later run, and do not add "one more section" first. A split moves detail down: the child gets the full description, and the parent keeps one short paragraph that tells what the child does and links to it.

**Where splitting stops.** Stop when a paper describes one capability at one altitude, and no trigger fires. Splitting is a judgment about *capability*, not a mirror of the code's directory structure or packages. A package boundary is not a reason to split, and the lack of one is not a reason to keep a paper whole.

**Layout.** Everything lives in a `.cluedoc/` folder at the repository root, split into two trees: `features/` holds the feature papers, and `terms/` holds the term entries (see *Terms — the Project's Vocabulary*). Every feature — leaf or parent — is a **folder** under `features/`, and its paper is a `README.md` inside that folder. Sub-features are subfolders.

```
.cluedoc/
├── README.md                      ← ROOT paper: the whole repository/app
├── features/                      ← the feature tree (no README of its own)
│   ├── authentication/
│   │   ├── README.md              ← the "Authentication" feature paper
│   │   ├── login/
│   │   │   └── README.md          ← sub-feature: "Login"
│   │   └── session-management/
│   │       ├── README.md          ← sub-feature: "Session Management"
│   │       └── token-refresh/
│   │           └── README.md      ← deeper sub-feature: "Token Refresh"
│   └── billing/
│       └── README.md
└── terms/                         ← the term tree
    ├── README.md                  ← term index
    └── …
```

The **root paper** (`.cluedoc/README.md`) is the entry point for the whole repository. It follows the same paper structure as any other. Its Related Work lists the top-level features (`features/<slug>/README.md`) as children, and links the term index (`terms/README.md`) once it exists. The root paper is the overview of the feature tree, so `features/` itself has no `README.md`: it is the only folder in `.cluedoc/` without a paper. Never put a feature folder directly under `.cluedoc/`.

Making every feature a folder (even leaves) keeps the structure uniform and lets a leaf grow sub-features later without any rename. Folder names are slugs: lowercase the feature title, replace spaces with hyphens, strip non-alphanumeric characters.

## How Cluedoc Builds Docs — Progressively, Both Directions

Cluedoc does **not** document the whole repository in one pass. It builds the documentation **progressively**, driven by code changes.

A software system is an organism: a code change propagates **both up and down** the feature hierarchy, so a single change can require updating parent *and* child papers.

- **Upward (what contains this):** scan **where the changed code is used** — call sites, imports, references. This reveals the larger feature the code participates in, and how the change affects that parent.
- **Downward (what this depends on):** scan **what the changed code uses** — the functions and modules it calls. These are its child features/collaborators, and the change may alter how they are described or which ones matter.

When code is added or changed, Cluedoc:

1. **Locates the code** and scans **both directions** — its callers (upward) and its callees (downward).
2. **Infers its purpose** — what capability this code serves, in language-neutral terms.
3. **Places it in the tree** — identifies the parent feature that contains it *and* the child features it builds on, up to a level that already has a paper (or the root), and down to the collaborators worth documenting. Place the change at the **deepest paper whose capability it belongs to**. If the change adds a new sub-capability, its place is a new child paper, not a new section in the paper that lists the same directory in `sources`.
4. **Creates or updates every affected paper** — parent, self, and children alike — placing each at the correct depth in `.cluedoc/features/`. A small change may touch one leaf; a structural change may ripple across several levels in both directions. Write each paper at its own altitude (see *Each level has its own altitude*): a new detail goes in the leaf, and a parent changes only if the parts or the main flow changed.
5. **Checks the altitude of each paper it touched** — apply the split rule to every paper this run wrote. If a trigger fires, split the paper now: create the child papers, move the detail into them, and reduce the parent to an overview. Also look for detail that belongs one level down (rules, limits, states, or failure cases of one part, in a parent paper) and move it. Do this check even when the change was small: papers get too big one small change at a time.
6. **Checks the terms those papers use** — for each paper it wrote, applies the triggers in *Terms — the Project's Vocabulary*: link terms that have an entry, and create or update an entry where a trigger fires. Look only at the papers this change touched; do not re-read the whole tree to hunt for terms.

```
   root paper ─────────────► update if the top-level picture shifted
        ▲  upward: "where is this used?" (callers)
        │
   parent feature ─────────► refine to reflect the changed sub-feature
        ▲
        │
   changed code ───────────► create/update its own paper
        │
        ▼
   child features ─────────► update the collaborators it now uses
        │  downward: "what does this use?" (callees)
        ▼
   deeper children ────────► add/refine if new dependencies appeared
```

Over many changes the tree fills in and sharpens from every direction. Early on it may be shallow; it deepens as features reveal both the structures that contain them and the collaborators they rely on.

## The `init` Command — Bootstrap and Wire-Up

`init` is the one-time way to *start* Cluedoc in a repository. Trigger it when the user runs `/cluedoc init`, says "cluedoc init", or asks to initialize/bootstrap/set up Cluedoc here. It does two things: lay down a shallow starter tree of papers, and wire up a persistent trigger so future sessions keep the docs in sync.

This is **not** a second documentation mode. `init` produces the same capability tree as the progressive build — it just does a fast, shallow first pass and stops. Everything after `init` is ordinary progressive updating.

### Job 1 — Generate the quick essential papers (shallow, breadth-first)

Create a starter skeleton, then let the progressive build deepen it later.

1. **Guard.** If `.cluedoc/` already has papers, do **not** overwrite. Tell the user it's already initialized and offer a normal sync instead. Only proceed when `.cluedoc/` is absent or empty.
2. **Find the top-level features.** Survey the repository and identify its handful of major capabilities in language-neutral terms (the same "capability, not code layout" judgment used everywhere in Cluedoc). Aim for a small set — typically 3–7 — not an exhaustive list.
3. **Write only two levels:**
   - The **root paper** (`.cluedoc/README.md`) — the whole-repository overview.
   - **One paper per top-level feature** (`.cluedoc/features/<slug>/README.md`).
   Each is a full paper: frontmatter (`title`, `sources`) plus the six sections and a hero visual, per *The Paper Structure*. Write each top-level paper at the parent altitude: name its main parts and how they work together, and leave their rules to the child papers that the progressive build writes later.
4. **Start the term tree.** If the root paper and the top-level papers depend on project terms that a reader must know (typically 1–5), write the term index (`.cluedoc/terms/README.md`) and one entry for each of those terms. If no term passes the bar in *Terms — the Project's Vocabulary*, write no term tree; the progressive build starts it later.
5. **Do not recurse.** Stop at the top level. Sub-features and narrower terms are left for the progressive build — this keeps `init` fast and honors the "progressive, not one pass" principle. The root's Related Work links the top-level papers and the term index you just created (they exist now, so the links are live — never link papers you haven't written).

### Job 2 — Wire up the sync trigger

Write a short, marker-delimited block into the repository's agent-instructions file so every future session is reminded to keep `.cluedoc/` in sync — closing the gap where a proactive update is missed because the agent never reached for the skill.

- **Target file.** Prefer `AGENTS.md` at the repository root. If it is absent, fall back to whatever agent-instructions file the repo already uses (for example `CLAUDE.md`, `GEMINI.md`, `.cursorrules`, or `.github/copilot-instructions.md`). If none exists, create `AGENTS.md`.
- **Idempotent.** Wrap the injected text in `<!-- cluedoc:start -->` … `<!-- cluedoc:end -->`. On re-run, replace the existing block in place — never duplicate it. When adding to a file that already has content, append the block after a blank line and leave the rest untouched.
- **Block content** (keep it short — point at the skill, don't restate it):

```markdown
<!-- cluedoc:start -->
## Documentation (Cluedoc)

This repository keeps human-readable, visual "papers" under `.cluedoc/`: one per feature in `features/`, and one per project term in `terms/`. After finishing a set of code changes, use the **cluedoc** skill to update every affected paper — parent, self, and children — so the docs stay in sync with the code. When answering questions about how the system works, consult these papers and append a short Reading Guide.
<!-- cluedoc:end -->
```

After both jobs, briefly report what was created: the root paper, the top-level feature papers, and which file received the trigger block.

## Keeping Papers in Sync

Because the docs track real code, the tree must stay consistent as features appear, move, and disappear:

- **New feature** → create its folder + `README.md`; add it to its parent's Related Work.
- **Feature grows sub-capabilities, or a split trigger fires** → split it: create subfolders for the new sub-features, move the fine-grained detail down, leave the parent paper as an overview that links to its children. Give each child the narrowest `sources` that realize it; the parent can keep the directory.
- **A paper you find is already too big** → split it in the same run, even if this change touched only one of its sections. Do not add to a paper that the split rule says must split.
- **Feature renamed or refocused** → rename the folder (new slug) and update every inbound hyperlink so no reference dangles.
- **Feature removed** → delete its folder and fix or remove links that pointed to it.
- **A paper changes how it uses a term** → check that term's entry, and update its definition or its list of feature papers.
- **Term renamed** → rename the entry's folder, add the old name to `aliases`, use the new name in every paper, and update every link to the entry.
- **No feature uses a term any more** → delete the entry, or merge it into its parent entry, and fix the links.

After any of these, verify that all Related Work hyperlinks still resolve.

## Abstract Prose, Anchored to Code

Papers are **about** the code but must never **contain** the code. The reading experience stays abstract and human-readable; the link to the implementation lives in structured metadata, out of the prose.

**In the prose — describe, don't quote.** Write about behavior, responsibilities, data, and concepts in plain domain language. Do **not** put into the body of a paper:
- Code snippets or excerpts
- Function, class, method, variable, or type names written as code symbols
- File paths, directory names, or line numbers
- Names of database tables, columns, internal settings keys, or internal error codes
- Language- or framework-specific implementation trivia (lock modes, protocol method names, status codes)
- Anything in inline code formatting (backticks). If a word needs backticks, it is a code symbol; describe the concept instead

**Describe the system as it is now, not its history.** A paper is not a changelog. Do not write issue or pull-request numbers, milestones, release names, or "this fix …". When a change adds a rule, write the rule where it belongs, at the altitude where it belongs, as if it was always there. The history lives in version control.

Name concepts the way a user or designer would ("the option's *value source*", "the *parse loop*"), not the way the compiler would (`getOptionValueSource()`). If you feel the urge to paste code to explain something, draw a visual instead.

**In the frontmatter — anchor to code.** So an agent (or curious reader) can still jump from a paper to the implementation, each `README.md` carries a `sources` list in YAML frontmatter pointing at the files or directories that realize the feature. This is the *only* place raw paths appear, and it is metadata, not narrative:

```markdown
---
title: Option Parsing
sources:
  - lib/option.js
  - lib/command.js   # option registration & the parse loop
---
```

Keep `sources` at the granularity of files or directories (not symbols or line numbers) so it survives ordinary refactors. When code moves, update `sources`; the prose usually needn't change at all — which is exactly the point of keeping them separate.

**`sources` may overlap across papers.** One file often contributes to several features (an entry point that implements part of many capabilities; a shared module that a "hub" feature and its consumers both draw on). Listing the same file under multiple papers is expected and correct — `sources` maps *feature → the code that realizes it*, not code → one owner. Do not force a file to belong to exactly one paper.

## Write in Simplified Technical English (ASD-STE100)

Write all paper prose in **ASD-STE100 Simplified Technical English** (STE). STE is a controlled language for technical documentation. It removes ambiguity and makes text easy to read for every reader, including non-native English speakers and translation tools. Papers are mostly *descriptive* writing, so the descriptive rules apply to most text; the procedural rules apply when a paper tells the reader to do something.

**Words.**
- Use simple, common words. Prefer the STE approved word where one exists: "start", not "commence" or "initiate"; "use", not "utilize" or "leverage"; "help", not "facilitate"; "show", not "illustrate".
- **One word, one meaning.** Use a word only in one meaning, and always use the same word for the same thing. When you name a concept (for example, "the *parse loop*"), use exactly that name everywhere in the paper and in related papers. Do not use synonyms for variety. If the term has an entry in `.cluedoc/terms/`, use the entry's title, never one of its aliases.
- You can use **technical names** (names of features, components, and domain concepts, such as "session token" or "middleware") and **technical verbs** of the domain (such as "parse", "serialize", "cache"). Use them only with their technical meaning.
- Do not use slang, idioms, metaphors, or marketing words ("seamless", "powerful", "under the hood", "magic").
- Use a verb to show an action. Do not change verbs into nouns: "the router *validates* the request", not "the router *performs validation of* the request".

**Noun clusters.** Do not use more than **three** nouns in a row. Break a longer cluster with a preposition: "the expiry time of the refresh token", not "the refresh token expiry time value".

**Verbs and voice.**
- Use only simple tenses: the **simple present** (the default in papers), the simple past, and the simple future.
- Use the **active voice**. Show who or what does the action: "the scheduler sends the job to a worker", not "the job is sent to a worker". Use the passive voice only when the actor is unknown or not important, and only in descriptive text.
- Do not use the "-ing" form of a verb as a verb or in a participle phrase: "when the server receives a request, it ...", not "upon receiving a request, the server ...". "-ing" words are permitted in technical names (for example, "token refresh", "load balancing").

**Sentences.**
- Descriptive sentences: **25 words maximum**. Procedural sentences: **20 words maximum**.
- Write **one topic per sentence**. If a sentence has two ideas, make two sentences.
- Do not remove articles ("the", "a", "an") or other words to make sentences shorter.
- Use connecting words ("then", "but", "because", "thus", "if") to show how sentences are related.
- Put a condition **before** the result: "If the token is expired, the server rejects the request."

**Paragraphs.**
- Write **one topic per paragraph**. A paragraph has **six sentences maximum**.
- Start each paragraph with a topic sentence that tells the reader what the paragraph is about.
- Use a vertical list when you describe more than two items, steps, or conditions.

**Instructions (procedural text).** When a paper tells the reader what to do (for example, how to extend a feature):
- Write the instruction as a command (imperative): "Add the new handler to the registry."
- Write one instruction per sentence. Combine two actions only when the reader does them at the same time.
- Put each step in a numbered list, in the order the reader does them.
- Start a warning or caution with a simple, clear command, then give the reason: "Do not change the key format. Existing sessions become invalid."

**Scope.** STE applies to every sentence a reader reads in a paper: the six sections, list items, table cells, and the labels in visuals (keep diagram labels short and use the same names as the prose). It does not apply to the frontmatter, to paper titles that are established names, or to quoted proper names.

## The Paper Structure

Every doc Cluedoc produces is a *paper* with YAML frontmatter (`title`, `sources`) followed by exactly these sections, in order:

1. **Hero visual** — a diagram that captures the essence of the subject at a glance (see *Visuals*): a diagram of its key flow or structure. Opens the paper before any prose.
2. **Abstract** — a short paragraph: what this part of the system is and why it exists.
3. **Introduction** — the problem it solves and the context a reader needs to start.
4. **Related Work** — hyperlinks to *other Cluedoc papers* that give the reader context. This is how the documentation forms a navigable graph.
5. **Description** — the substance, at the paper's altitude (see *Each level has its own altitude*). In a leaf: how the capability works, its rules, states, and failure cases. In a parent: its parts, how they work together, and one short paragraph per child that links to the child paper. Heavy use of visuals.
6. **Conclusion** — what to take away; where the reader might go next.

## Visuals Are Mandatory

Papers must be **visual**. Never explain a system or concept in prose alone when a visual would make it clearer. Use a visual aid whenever describing structure, flow, relationships, states, or sequences.

Choose the form that fits the subject best:
- **Mermaid diagrams** — for structure, flows, relationships, state, sequences (graphs, flowcharts, sequence diagrams, state diagrams, ER diagrams, etc.).
- **CLI-style text graphics** — for things that read better as monospace/terminal art: directory trees, ASCII boxes-and-arrows, tables, timelines, layouts.

Pick whichever communicates the idea most clearly. Every paper opens with a **hero visual** — a diagram (Mermaid or CLI graphic) of its key flow or structure — and uses additional visuals throughout the Description.

## Related Work = the Link Graph

"Related Work" is the connective tissue of the documentation. When a paper depends on, builds upon, or is clarified by another paper, cite it there as a hyperlink to that paper's `README.md`. This lets a reader traverse the docs like a citation graph — landing on any paper and walking outward to the context they need.

Related Work carries **all** cross-paper links, including hierarchy links:
- The **parent feature** paper (the folder above). For a top-level feature, the parent is the root paper, two folders up (`../../README.md`), because `features/` has no paper.
- **Child sub-feature** papers (the folders below).
- Any **non-adjacent** papers that provide useful context, anywhere in the tree.

Guidelines:
- Prefer linking to Cluedoc papers over re-explaining shared concepts.
- Every listed reference must be a working relative hyperlink (e.g. `../README.md`, `./login/README.md`). A link between the two trees climbs to `.cluedoc/` first, for example `../../terms/party/customer/README.md` from a top-level feature paper.
- **Link only papers that already exist. Never create a dead link to a planned-but-unwritten paper.** Because the tree is built progressively, many features will be known before they are documented. Refer to such a feature by name in plain text (no link), or — if it is important context — write its paper first, then link it. A missing paper you keep wanting to cite is a signal to write it next.

## Terms — the Project's Vocabulary

The "one word, one meaning" rule needs a place where each word gets its meaning. That place is the **term tree**, `.cluedoc/terms/`. Each **entry** defines one term that the papers use. The term tree also answers questions that compare terms ("how does a sales order differ from a purchase order?"): no single feature owns that answer, but the entry for the broader term does.

**What gets an entry.** Write an entry only for a term that is specific to this project. Do not write entries for general technical words ("staging table", "middleware") unless this project gives them its own meaning or its own rules. A term needs an entry when at least one of these is true:
- **Several features use it.** Two or more feature papers use the term. Move the definition to an entry, and link to it from those papers.
- **It is easy to confuse.** The term has more than one meaning in the project (for example, "customer" means a mall in one feature and a supplier in another), or two terms are easy to mix up. Write an entry for each term, and compare them in their shared parent entry.
- **A comparison question needs a home.** The answer to a question compares terms more than it explains one feature. Put that answer in the shared parent entry.
- **The root or a top-level paper depends on it.** A reader cannot follow the overview without the term.

A term that only one feature uses, with no risk of confusion, stays defined in that feature paper.

**Layout: "is a kind of", broader terms higher.** The term tree uses the same folder rules as the feature tree: every entry is a folder with a `README.md`, and folder names are slugs of the term. A narrower term is a subfolder of the broader term it is a kind of. A parent entry is where its children are compared: the entry for "business document" holds the table that compares a sales order, an online order, and a purchase order.

```
.cluedoc/terms/
├── README.md                  ← term index: every term, grouped by its top-level entry
├── business-document/
│   ├── README.md              ← what a document is; how the kinds differ
│   ├── sales-order/
│   │   ├── README.md
│   │   └── online-order/
│   │       └── README.md      ← a sales order that came from the mall feed
│   └── purchase-order/
│       └── README.md
└── party/
    ├── README.md              ← who the system deals with
    └── customer/
        └── README.md          ← the mall, sub-account, and supplier meanings
```

- **One parent only.** If a term is a kind of two broader terms, put it under the one that explains it best, and link the second in its Related Work.
- **Grow in both directions.** When you add an entry, check whether a broader parent term exists or should exist. When an entry gets long, move its narrower terms into child entries.

**The term index** (`.cluedoc/terms/README.md`) is the root of the term tree. It is a paper like any other. Its hero visual shows the top levels of the term tree, and its Description lists every entry, grouped by top-level entry, with a one-line definition. Its Related Work links the root paper and the top-level entries. Update it whenever you add, rename, or remove an entry.

**An entry is a short paper.** It uses the same six sections, but each is brief:

| Section | In an entry |
|---|---|
| Hero visual | Where the term sits: its parent, its children, and the terms next to it, or a comparison table of its children |
| Abstract | A one-sentence definition |
| Introduction | Why the term matters, and the aliases people use for it |
| Related Work | The parent entry, the child entries, and the feature papers that use the term |
| Description | Properties, the differences from terms that are easy to confuse with it, and examples |
| Conclusion | The one thing to remember |

The frontmatter has `title` (the term, exactly as papers write it) and, optionally, `aliases` (other names people use) and `sources` (files where the concept lives in code, if any):

```markdown
---
title: Online Order
aliases: [mall order, feed order]
sources:
  - src/intake/
---
```

The list of feature papers that use the term lives only in Related Work, not in the frontmatter. Keep it to the papers that actually use the term.

**How feature papers use terms.**
- **Link the first use.** The first time a paper uses a term that has an entry, link the term to the entry, for example `[online order](../../terms/business-document/sales-order/online-order/README.md)`. Do not link later uses in the same paper.
- **Use the entry's title.** Write the term exactly as the entry's title. Never use an alias in the prose.
- **No dead links.** A term without an entry stays plain text, the same rule as Related Work.

## Reading Guide — Recommend Papers When Answering Questions

The papers are not only for writing; they are a map for reading. Whenever the user asks a question about **how the system works** — a feature, a flow, an architectural decision, "where does X happen", "how does Y work" — answer the question first, then **append a short "Reading Guide"** that points them at the Cluedoc papers most worth reading to go deeper on that question.

**When to append a guide.** Only when both hold:
- The question is about understanding the system (its behavior, structure, or design) — not a pure coding task, a shell command, or a question unrelated to this repository.
- A `.cluedoc/` folder with papers actually exists. If it does not, say nothing about a reading guide (optionally suggest running Cluedoc to generate the docs), and never invent papers or links.

**How to build the guide.**
1. **Map the question to features.** Identify which capabilities the question touches, then find the papers that cover them — start from the root paper and walk the feature tree / Related Work graph, the same structure Cluedoc writes. If the question asks what something *is*, or how two things differ, start from the term entry (or the shared parent entry), then go on to the feature papers that use the term.
2. **Pick the entry point, then the path.** Recommend the single best paper to start from, followed by the few papers that build the necessary context around it (parents for the big picture, children for detail, non-adjacent papers for cross-cutting concerns). Order them as a **suggested reading sequence**, not an unranked list.
3. **Keep it short.** Typically 2–5 papers. More than that is a table of contents, not a guide — prefer the most load-bearing ones.
4. **Say why each matters.** One clause per entry: what the reader gets from it and why it's relevant to *their* question.

**Rules.**
- **Link only papers that exist** — the same dead-link rule as Related Work. If the ideal paper hasn't been written yet, name the feature in plain text and (optionally) note it as a gap worth documenting. Never fabricate a path.
- Use working relative hyperlinks to each paper's `README.md`, resolved from the repository root (e.g. `.cluedoc/features/authentication/README.md`).
- The guide **supplements** the answer; it never replaces answering the question. Do not defer the reader to the papers instead of responding.

**Format.** Close the answer with a compact section, for example:

```markdown
### Reading Guide
1. [Authentication](.cluedoc/features/authentication/README.md) — start here for the overall login flow your question is about.
2. [Session Management](.cluedoc/features/authentication/session-management/README.md) — how the session your request creates is tracked afterward.
3. [Token Refresh](.cluedoc/features/authentication/session-management/token-refresh/README.md) — the specific mechanism behind the expiry behavior you asked about.
```
