---
name: dualist
description: "Installs, builds, and troubleshoots the offline Android task app and its adaptive interface."
---

# Dualist

## Project context

Dualist is an offline-first Android to-do list. Tasks are stored locally in Room, and the Material 3 interface uses an adaptive list-detail layout for different window sizes.

## Workflow

Use the bundled documentation below. Check the project overview for its source review: a source declaration does not establish release availability or live deployment.

1. Distinguish installing a published build from building the app. Use the quickstart and check the target device against the reviewed source.
2. For UI issues, record the window size and navigation state. For storage issues, reproduce offline with disposable tasks before considering any action that could erase data.
3. Verify that a test task survives an app restart without network access.

## Reference index

Match the task or symptom to the descriptions below and open only the applicable local Markdown files.

<!-- Generated reference index. Run python scripts/build_index.py. -->

- [Project overview](references/index.md) — Choose a workflow, identify supported features, and check what the source review verified.
- [Development](references/development.md) — Set up the source checkout, configure dependencies, and run the documented build or tests.
- [Getting started](references/getting-started.md) — Check prerequisites, install or build the project, and verify the first working result.
