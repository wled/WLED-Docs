# Thanks for improving the WLED Docs!

This is the official [WLED](https://github.com/wled/WLED) user documentation, published at [kno.wled.ge](https://kno.wled.ge) with [Starlight](https://starlight.astro.build/). Every fix and addition helps other users, so thank you! 😊

## The easiest way to start

Click the pencil icon at the top right of any page on [kno.wled.ge](https://kno.wled.ge), or open a Markdown file here on GitHub and click the pencil. Make your edit, choose "Commit changes", and GitHub creates a pull request from your fork automatically.

## Making a bigger change

For larger edits, work from a branch in your own fork rather than your `main` branch. That way you can keep updating the PR while `main` stays clean.

1. Fork this repository and create a branch.
2. Edit the Markdown files under `docs/`.
3. Preview locally (see below).
4. Open a pull request against the `main` branch.

Please keep each PR focused on one topic, and add a short description of what you changed and why. No need to write an essay.

When you open the PR, GitHub pre-fills the description with a short what/why prompt. Fill it in rather than deleting it.

## Writing Style

We're harmonizing the docs for readability, so please follow the conventions in [AGENTS.md](AGENTS.md) (our contributor and AI-agent instructions). The short version:

- Write in **English**, in an informal, friendly tone. Contractions are welcome.
- Use **Title Case** for short page title and section headings, **Sentence case** for longer titles.
- Keep sentences short and simple, so non-native English speakers can follow easily.
- Be concise: drop filler like "it is worth noting that" or "simply".
- Prefer plain words: "use" over "leverage", "feature" over "functionality".
- Only claim what the evidence supports (don't write "proves" when it "suggests").
- Use Starlight asides (`:::note`, `:::tip`, `:::caution`, `:::danger`) for callouts.
- Store images in `public/assets/images/content/`, not on external hosts. The WLED-Utils effect GIFs are the one exception.
- Use root-relative internal links without the file extension, e.g. `[Segments](/features/segments)`.

The full [PR review checklist](AGENTS.md#pr-review-checklist) in AGENTS.md is what maintainers check against.

## Adding a new page

A new page won't appear in the menu until it's registered in `src/sidebar.mjs`. See the [README](README.md) for a step-by-step example.

## Previewing Locally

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

## Deployment

You don't need to deploy anything. Merges to `main` trigger a GitHub Actions workflow that builds the site and publishes it to [kno.wled.ge](https://kno.wled.ge) automatically.

## Code of Conduct

Please be kind. This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md).
