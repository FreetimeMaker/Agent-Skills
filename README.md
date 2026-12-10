# Agent-Skills

[![skills.sh](https://skills.sh/b/freetimemaker/agent-skills)](https://skills.sh/freetimemaker/agent-skills)

The official Agent Skills for Freetime Maker products, based on the [current Freetime Docs](https://docs.free-time.me/).

## Skills

- [All API](skills/all-api/SKILL.md) — API integration, authentication, and troubleshooting.
- [Dualist](skills/dualist/SKILL.md) — offline Android task app setup and development.
- [Freetime Core](skills/freetime-core/SKILL.md) — Kotlin modules and Windows and JavaScript ports.
- [GeoWeather](skills/geoweather/SKILL.md) — Android setup, forecasts, alerts, and widgets.
- [License Generator](skills/license-generator/SKILL.md) — offline license files with the CLI or Linux GUI.
- [Luma Store](skills/luma-store/SKILL.md) — public catalog, custom clients, and developer submissions.
- [MD-Blog](skills/md-blog/SKILL.md) — static deployment, API posts, and bundled Markdown fallback.
- [Multi AI Chat](skills/multi-ai-chat/SKILL.md) — JetBrains plugin setup, compatibility, and provider configuration.
- [SuperSMP Companion](skills/supersmp-companion/SKILL.md) — Android app installation and development.
- [XMRiGUI](skills/xmrigui/SKILL.md) — Linux and Windows setup and troubleshooting.
- [Freetime Package Repositories](skills/freetime-repositories/SKILL.md) — APT, DNF/YUM, F-Droid, and Maven/Gradle sources.

## How the skills are organized

Like [kotlin-footguns](https://github.com/maxrave-dev/kotlin-footguns), each product skill has a short `SKILL.md` index and standalone topic files under `references/`. Each index entry tells the agent when to open the file. Browse all topics in the [catalog](CATALOG.md).

The references contain the actual guides: setup commands, API contracts, and troubleshooting details are available without visiting the docs site. Downloading dependencies or using remote services can still require network access. For cross-product links, install both skills.

## Installation

### Claude Code plugin

After this layout is published to GitHub, add the marketplace and install the bundle:

```text
/plugin marketplace add FreetimeMaker/Agent-Skills
/plugin install freetime-agent-skills@freetime-maker
```

### Install with the skills.sh CLI

List available skills or install one by name:

```sh
npx skills@latest add FreetimeMaker/Agent-Skills --list
npx skills@latest add FreetimeMaker/Agent-Skills --skill freetime-core
```

Omit `--skill` to choose from the full collection interactively.

For manual installation, copy a complete product directory from `skills/` into your agent’s skill directory, such as `.agents/skills/` for a Codex project. Keep `references/` alongside `SKILL.md`. Then ask for the matching task or name the skill explicitly, for example `$freetime-core` in Codex.

## Publishing on skills.sh

From the repository root, run `npx skills@latest add . --list` to verify that the CLI discovers the skills without installing them. Publish the changes to the default branch of the public `FreetimeMaker/Agent-Skills` GitHub repository.

Skills appear on skills.sh after users install them from the GitHub repository with CLI telemetry enabled. Listing the skills locally or opening the repository page does not trigger indexing. No separate publish command or npm package is required. The root `skills.sh.json` controls how the skills are grouped on the repository page once indexed.

## Maintaining the catalog

Edit the topic’s `description` in its Markdown frontmatter, then run `python scripts/build_index.py` to refresh the skill indexes and `CATALOG.md`. Run `python scripts/build_index.py --check` to verify that the generated files are current and local Markdown targets in the references exist.

The bundled v2.x guides come from [Freetime Docs revision `cf4ab3a`](https://github.com/FreetimeMaker/Freetime-Docs/tree/cf4ab3acc8600eee91134e1ae5934f46d38e50d7/docs/projects), © 2026 Freetime Maker, distributed under [GPL-3.0](LICENSE). The guides are a snapshot, not a live update. Check the project’s bundled Source review and your own checkout before applying version-specific guidance.
