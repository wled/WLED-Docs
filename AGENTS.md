# AGENTS.md

## Repository Overview

This is the official user documentation for [WLED](https://github.com/wled/WLED), published at [kno.wled.ge](https://kno.wled.ge) using [Starlight](https://starlight.astro.build/).

All documentation is written in **English**. Contributors improve docs by editing Markdown files and submitting pull requests.

[WLED](https://github.com/wled/WLED) is an open source firmware - written mainly in C++ using platformIO and node.js tooling - for ESP32/ESP8266 microcontrollers controlling addressable LEDs, with a web UI and various networking APIs for custom integrations. WLED is licensed under EUPL-1.2.

---

## Repository Structure

```
WLED-Docs/
├── docs/                   # All documentation pages (.md or .mdx)
│   ├── index.mdx           # Landing page
│   ├── basics/             # Getting started, installation, compatibility, FAQ
│   ├── features/           # WLED feature pages (effects, segments, presets, etc.)
│   ├── interfaces/         # API and protocol docs (JSON API, MQTT, E1.31, etc.)
│   ├── advanced/           # Wiring, compilation, custom features, etc.
│   └── about/              # Contributors, roadmap, privacy policy
├── src/
│   ├── components/         # Astro components (hero, footer, Akemi notes)
│   ├── styles/custom.css   # Theme colors
│   └── sidebar.mjs         # Navigation
├── public/                 # Static files, served unchanged from the site root
│   └── assets/images/content/ # Preferred location for inline images
├── astro.config.mjs        # Site config and redirects
└── README.md               # Contributor guide
```

---

## Agent Contributor Rules

### No agent-posted replies

Reviewer time is limited, and checking long AI-generated explanations for reasoning errors and hallucinations is costly.

- **Never post** replies to reviewer comments or discussions, and **never create issue tickets**, on the user's behalf. You may help the user draft the text locally; the human reviews it and posts it themselves.
- Creating or updating pull requests remains allowed. Keep PR descriptions concise and factual, and include a summary written by the user in their own words, leading with what they want to achieve or what bothers them in plain language.

### Attribution for PR Descriptions, Comments and Replies

- When creating PR descriptions or drafting responses to comments, always add this as the very last line: _You are interacting with an AI system_
- - Your harness may add this trailer automatically. Do not add a duplicate.

### Attribution for Commits

For every commit you create in this repository, ensure the commit message includes a `Co-authored-by:` trailer identifying the large language model and agent platform:

```text
Co-authored-by: MODEL NAME/VERSION (AGENT PLATFORM) <COAUTHOR EMAIL>
```
- Your harness may add this trailer automatically. Do not add a duplicate; ensure the resulting trailer identifies both the model and platform.
- Replace the placeholders with the model name/version reported by your runtime and the agent platform (e.g. Codex, Claude Code). Write `unknown` for unavailable model details; do not guess.
- Use the platform's configured co-author email, or `agent@example.invalid` if none is available.
- Include exactly one trailer per distinct platform/model pair that contributed to the commit, after a blank line at the end of the commit message. Preserve existing human co-author trailers.

--- 

## Page Conventions

Every documentation page must begin with a YAML front matter block:

```yaml
---
title: Page Title
---
```

- `title` is required and must match the entry in `src/sidebar.mjs`. It is shown as the page heading.
- Add `tableOfContents: false` to hide the table of contents, only when there is a clear design reason.
- Use `.md` for normal pages. Use `.mdx` only when the page needs components such as tabs. In `.mdx` files, escape literal `{`, `}` and `<` outside of code with a backslash.

---

## Navigation Registration

Every new page **must** also be registered in `src/sidebar.mjs`. Pages not listed there will not appear in the site navigation.

```js
{ label: "Page Title", slug: "section/filename" },
```

When you rename or move a page, add a redirect from the old path in `astro.config.mjs`.

---

## Markdown Style

- **Headings**: Use `##` for top-level sections within a page. Do not use `#`, the page title already is the top-level heading. Use `###` and `####` for sub-sections.
- **Callouts**: Use Starlight asides: `:::note`, `:::tip`, `:::caution` and `:::danger`, with an optional title (`:::tip[Title]`) and a closing `:::`.
- **Tabs**: Use the `<Tabs>` and `<TabItem label="...">` components (`.mdx` only).
- **Akemi notes**: Use `<Akemi>Extra details.</Akemi>` for extra information that opens when the reader clicks Akemi (`.mdx` only). See `docs/interfaces/websocket.mdx`.
- **Tables**: Use standard GFM pipe tables.
- **Code blocks**: Use fenced code blocks with a language hint (e.g., ` ```yaml `).
- **Bold/Italic**: Use `**bold**` for important terms. Use `_italic_` sparingly.
- **Line breaks**: A trailing two-space line break (or `<br />`) is used to force a line break within a paragraph where needed.
- **Internal links**: Use root-relative paths without the file extension, e.g. `[Segments](/features/segments)`.
- **External links**: Use standard Markdown link syntax. Prefer linking to stable, canonical URLs.

---

## Images

- Store images in `public/assets/images/content/` whenever possible. Avoid external image hosting — the external resource could disappear at any time.
- Reference images using a root-relative path, without `public`. To set a size, use an `<img>` tag with a `width`:
  ```markdown
  ![Alt text](/assets/images/content/my-image.png)
  <img src="/assets/images/content/my-image.png" alt="Alt text" width="320" />
  ```
- Animated GIFs hosted on `raw.githubusercontent.com/scottrbailey/WLED-Utils/` are used extensively in the Effects table and are acceptable for that page.

---

## PR Review Checklist

When reviewing a pull request, verify the following:

### Content

- [ ] All text is in **English**.
- [ ] Content is accurate and consistent with the current WLED feature set. Validate WebUI descriptions against the Web Interface source code in https://github.com/wled/WLED/tree/main/wled00/data . Validate API descriptions (JSON, HTTP, MQTT) and feature descriptions against the related source code in https://github.com/wled/WLED/tree/main/wled00 .
- [ ] No duplicate content — check whether similar information already exists on another page and cross-link instead.
- [ ] Links are valid — no broken internal or external links.
- [ ] Images are stored in `public/assets/images/content/` (not external hosting) unless they are GIF previews from the known WLED-Utils repository.

### Formatting

- [ ] Front matter block (`---`) is present and includes a `title` field.
- [ ] Page title in front matter matches the entry in `src/sidebar.mjs`.
- [ ] Heading hierarchy is correct (`##` → `###` → `####`, no skipping levels).
- [ ] Callouts use the correct type (`note`, `tip`, `caution`, `danger`) for the context.
- [ ] Tables are properly formatted with pipe characters.
- [ ] Code blocks use language identifiers.
- [ ] No unintentional trailing whitespace (two trailing spaces are allowed for forced line breaks).

### Writing Style & Readability

- [ ] Tone is **informal, friendly, and inviting** — avoid overly formal or academic language.
- [ ] Title case: Use title case for short page titles and section headings; articles and short prepositions stay lowercase, sentence-style titles use sentence case.
- [ ] Language is **simple and clear** —  clear sentences, common words preferred, no unexplained jargon — so non-native English speakers can easily follow.
- [ ] Logic is easy to follow, examples are kept simple.
- [ ] Claim calibration: Calibrate verbs to evidence; do not write "proves" when the evidence is "suggests". Avoid making strong claims such as 'qualified', 'fully validated', 'production-ready' or 'full lifecycle coverage'. Prefer neutral wording to describe what was actually tested.
- [ ] No grammar or spelling mistakes.
- [ ] Express coordinate ideas in the same grammatical form.
- [ ] Wording is **concise** — remove filler phrases (e.g. "it is worth noting that", "basically", "simply") and redundant sentences.
- [ ] Prefer "use" over "leverage", "method" over "methodology", "feature" over "functionality".
- [ ] Contractions (e.g. "you'll", "don't", "it's") are welcome — they help keep the tone approachable.
- [ ] Avoid idioms or culture-specific phrases (e.g. "beating around the bush", "get your ducks in a row") — they are hard to understand when translated literally into other languages.
- [ ] Avoid low-value filler phrases and weak transitions such as “note that”, “please note”, “it should be noted that”, “in order to”, “of course”, “likewise”, and “on the contrary” when they add no meaning. Rewrite the sentence directly. Encouraging wording like “You can now do it!” is fine when it adds clarity or warmth.
- [ ] Smileys 😊, concrete examples, and images/diagrams/illustrations are encouraged where they help readers grasp the main message.

### Navigation

- [ ] If a new page is added, it is registered in `src/sidebar.mjs` at the correct location.
- [ ] If a page is renamed or moved, the sidebar entry and all internal links to it are updated, and a redirect is added.

### Scope

- [ ] Changes are limited to documentation. This repository does not contain WLED firmware code.
- [ ] PR does not introduce changes to `src/sidebar.mjs` or `astro.config.mjs` that alter unrelated pages or nav structure.

---

## Local Preview

To preview the site locally before submitting:

**Node.js** ([version 24](https://nodejs.org/) or newer):
```bash
npm ci
npm run dev
```

**Docker:**
```bash
docker build -t wled-docs .
docker run --rm -it -p 4321:4321 -v ${PWD}/docs:/site/docs -v ${PWD}/src:/site/src -v ${PWD}/public:/site/public wled-docs
```

Then visit <http://localhost:4321>.

---

## Automated Deployment

Merges to `main` trigger the GitHub Actions workflow (`.github/workflows/main.yml`), which builds the site with Astro and deploys it to GitHub Pages automatically. There is no manual deployment step required.


## General Guidelines

- **Provide references** when making analyses or recommendations. Base them on the correct branch or PR.
- **When unsure, say so.** Gather more information rather than guessing.
- Support factual claims with verifiable citations, references or concrete evidence; **never fabricate citations**.
- **Acknowledge good patterns** when you see them. Positive feedback always helps.
- When updating an existing PR, retain the original description. Only modify it to ensure technical accuracy. Add change logs after the existing description.
- No force-push on open PRs
