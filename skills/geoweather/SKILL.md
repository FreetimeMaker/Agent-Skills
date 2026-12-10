---
name: geoweather
description: "Sets up and troubleshoots the Android weather app, including forecasts, alerts, and widgets."
---

# GeoWeather

## Project context

Forecasts, weather alerts and home-screen widgets for Android.

## Workflow

Use the bundled documentation below. Check the project overview for its source review: a source declaration does not establish release availability or live deployment.

1. Decide whether the user needs installation help, app configuration, or a source build. Check Android requirements in the matching guide.
2. Isolate failures by surface: forecast in the app, alerts, or widget. Record app version, Android version, and relevant settings or permissions; avoid collecting precise location unnecessarily.
3. Verify forecasts in the app before testing widget refresh or alert behavior separately.

## Reference index

Match the task or symptom to the descriptions below and open only the applicable local Markdown files.

<!-- Generated reference index. Run python scripts/build_index.py. -->

- [Project overview](references/index.md) — Choose a workflow, identify supported features, and check what the source review verified.
- [Architecture](references/architecture.md) — Trace data and runtime behavior through the relevant project components before debugging or changing them.
- [Configuration](references/configuration.md) — Configure GeoWeather settings and check provider, location, and permission requirements.
- [Features](references/features.md) — Check the expected behavior of forecasts, alerts, widgets, and other GeoWeather features.
- [Getting started](references/getting-started.md) — Check prerequisites, install or build the project, and verify the first working result.
- [Installation](references/installation.md) — Choose a GeoWeather installation path and check Android requirements.
- [Troubleshooting](references/troubleshooting.md) — Match an observed failure to its likely cause and follow the documented checks.
