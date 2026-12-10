# Agent-Skills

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

### Editable files for other agents

```sh
npx skills@latest add FreetimeMaker/Agent-Skills
```

For manual installation, copy a complete product directory from `skills/` into your agent’s skill directory, such as `.agents/skills/` for a Codex project. Keep `references/` alongside `SKILL.md`. Then ask for the matching task or name the skill explicitly, for example `$freetime-core` in Codex.

## Maintaining the catalog

Edit the topic’s `description` in its Markdown frontmatter, then run `python scripts/build_index.py` to refresh the skill indexes and `CATALOG.md`. Run `python scripts/build_index.py --check` to verify that the generated files are current and local Markdown targets in the references exist.

The bundled v2.x guides come from [Freetime Docs revision `cf4ab3a`](https://github.com/FreetimeMaker/Freetime-Docs/tree/cf4ab3acc8600eee91134e1ae5934f46d38e50d7/docs/projects), © 2026 Freetime Maker, distributed under [GPL-3.0](LICENSE). The guides are a snapshot, not a live update. Check the project’s bundled Source review and your own checkout before applying version-specific guidance.
