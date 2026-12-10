---
name: xmrigui
description: "Sets up and troubleshoots XMRiGUI and its XMRig configuration on Linux and native Windows."
---

# XMRiGUI

## Project context

XMRiGUI is a desktop frontend for [XMRig](https://github.com/xmrig/xmrig). It manages miner processes and displays their output; XMRig does the mining. The Linux app uses Python and PyQt6; the native Windows port uses C# and WinUI 3.

## Workflow

Use the bundled documentation below. Check the project overview for its source review: a source declaration does not establish release availability or live deployment.

1. Select the Linux quickstart or native Windows guide before giving setup steps. Confirm the user controls the machine and has approved running XMRig.
2. Check the GUI and engine separately: verify the documented engine path and configuration before running a supervised test. Redact sensitive configuration from reports.
3. Do not assume Linux paths, dependencies, or releases apply to Windows. Verify the available artifact and check logs for the first actionable error.

## Reference index

Match the task or symptom to the descriptions below and open only the applicable local Markdown files.

<!-- Generated reference index. Run python scripts/build_index.py. -->

- [Project overview](references/index.md) — Choose a workflow, identify supported features, and check what the source review verified.
- [Development](references/development.md) — Set up the source checkout, configure dependencies, and run the documented build or tests.
- [Getting started](references/getting-started.md) — Check prerequisites, install or build the project, and verify the first working result.
- [Troubleshooting](references/troubleshooting.md) — Match an observed failure to its likely cause and follow the documented checks.
- [Windows](references/windows.md) — Install or build the native WinUI port and verify the XMRig engine on Windows.
