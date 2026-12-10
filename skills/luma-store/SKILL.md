---
name: luma-store
description: "Supports Android catalog browsing, custom clients, package sources, browser games, and developer submissions for Luma Store."
---

# Luma Store

## Project context

Luma Store combines an Android app-store client, public web discovery, a multi-platform games catalog and an authenticated developer dashboard. Published catalog records, developer submissions and personally tracked release URLs are separate workflows—not three names for the same feed.

## Workflow

Use the bundled documentation below. Check the project overview for its source review: a source declaration does not establish release availability or live deployment.

1. Route public browsing, custom API clients, developer submissions, and browser games to their own guides. Public browsing does not require developer sign-in.
2. For catalog clients, use the verified versioned route and distinguish the store app ID from a package name. Do not assume the unversioned deployment alias works.
3. For submissions, check the developer session, supported public forge repository, verified write access, and Android APK data. Use the intended Supabase project; keep privileged keys server-side.

## Reference index

Match the task or symptom to the descriptions below and open only the applicable local Markdown files.

<!-- Generated reference index. Run python scripts/build_index.py. -->

- [Project overview](references/index.md) — Choose a workflow, identify supported features, and check what the source review verified.
- [Android](references/android.md) — Build or configure the Luma Store Android client and verify platform requirements.
- [Browser games](references/browser-games.md) — Browse or publish browser games and check the requirements of the separate games catalog.
- [Custom clients](references/custom-clients.md) — Integrate a custom Luma client and distinguish catalog reads from authenticated operations.
- [Developer dashboard](references/developer-dashboard.md) — Set up the Luma dashboard, developer authentication, and publishing configuration.
- [Getting started](references/getting-started.md) — Check prerequisites, install or build the project, and verify the first working result.
- [Sources](references/sources.md) — Choose and troubleshoot built-in, community, or directly tracked Luma sources.
- [Submissions](references/submissions.md) — Prepare app submissions and verify public repository access, APK details, and submission status.
- [Troubleshooting](references/troubleshooting.md) — Match an observed failure to its likely cause and follow the documented checks.
