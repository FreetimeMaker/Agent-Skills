---
name: freetime-core
description: "Selects and integrates Freetime Core modules for Android, desktop JVM, native Windows, and JavaScript."
---

# Freetime Core

## Project context

Modular Kotlin Multiplatform building blocks for Android and desktop JVM applications. Adopt only the libraries you need; no Freetime account or Luma Store installation is required. The project uses open-source dependencies and is licensed under [GPL-3.0](https://github.com/FreetimeMaker/Freetime-Core/blob/b97382d07475c4a35bf4a40c4ee7c5223f855c6b/LICENSE).

## Workflow

Use the bundled documentation below. Check the project overview for its source review: a source declaration does not establish release availability or live deployment.

1. Identify the consumer target first. Use the Kotlin quickstart for Android or desktop JVM and the relevant port guide for Windows or JavaScript; do not assume feature parity.
2. Check the consuming project for pinned versions and repository declarations. Select only the modules required; consult the warning-module guide for Freetime Warn.
3. Verify dependency resolution and exercise the relevant sample or consumer target before recommending an upgrade.

## Reference index

Match the task or symptom to the descriptions below and open only the applicable local Markdown files.

<!-- Generated reference index. Run python scripts/build_index.py. -->

- [Project overview](references/index.md) — Choose a workflow, identify supported features, and check what the source review verified.
- [Design](references/design.md) — Check module boundaries and design conventions before changing or consuming Freetime Core.
- [Freetime warn](references/freetime-warn.md) — Integrate the Freetime Warn module and check how messages are delivered.
- [Getting started](references/getting-started.md) — Check prerequisites, install or build the project, and verify the first working result.
- [Javascript](references/javascript.md) — Use the JavaScript port instead of Kotlin artifacts when targeting JavaScript.
- [Modules](references/modules.md) — Select the Freetime Core modules and dependency coordinates needed by a consumer.
- [Troubleshooting](references/troubleshooting.md) — Match an observed failure to its likely cause and follow the documented checks.
- [Windows](references/windows.md) — Select projects and tooling for the native Windows port instead of the JVM modules.
