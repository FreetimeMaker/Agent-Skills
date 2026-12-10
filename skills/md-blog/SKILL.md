---
name: md-blog
description: "Builds and deploys MD-Blog and diagnoses API-backed posts, Markdown fallback, and static post routes."
---

# MD-Blog

## Project context

A static homepage and browser-rendered blog backed by [All API](../all-api/references/index.md). GitHub Pages serves generated HTML shells; post content requires JavaScript and uses the live API with a bundled Markdown fallback.

## Workflow

Use the bundled documentation below. Check the project overview for its source review: a source declaration does not establish release availability or live deployment.

1. Use the quickstart to build and preview. Check the homepage, blog listing, and a generated post URL separately.
2. Edit bundled fallback posts in `public/blogs/` and keep filename slugs unique regardless of case. A successful API listing does not merge bundled posts. Rebuild after edits; the preview has no watcher.
3. When changing the backend, update both `scripts/post-pages.js` and `public/scripts/blog.js`. Test a successful API response and a fallback scenario before deploying `dist`.

## Reference index

Match the task or symptom to the descriptions below and open only the applicable local Markdown files.

<!-- Generated reference index. Run python scripts/build_index.py. -->

- [Project overview](references/index.md) — Choose a workflow, identify supported features, and check what the source review verified.
- [Architecture](references/architecture.md) — Trace data and runtime behavior through the relevant project components before debugging or changing them.
- [Getting started](references/getting-started.md) — Check prerequisites, install or build the project, and verify the first working result.
- [Troubleshooting](references/troubleshooting.md) — Match an observed failure to its likely cause and follow the documented checks.
