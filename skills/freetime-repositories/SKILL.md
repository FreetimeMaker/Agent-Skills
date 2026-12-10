---
name: freetime-repositories
description: "Configures Freetime package sources for APT, DNF/YUM, F-Droid, and Maven/Gradle."
---

# Freetime Package Repositories

## Project context

[Freetime Repository](https://repo.free-time.me/) hosts packages for Android, Linux, Java and Kotlin. [FreetimeMaker/Repoitories](https://github.com/FreetimeMaker/Repoitories) contains the package trees and publishing workflows. To install packages or resolve dependencies, use the hosted endpoint for your client; you do not need to clone the GitHub repository.

## Workflow

Use the bundled documentation below. Check the project overview for its source review: a source declaration does not establish release availability or live deployment.

1. Choose the guide for the actual package manager and match the OS, distribution, or Gradle repository scope before editing configuration.
2. Use the documented source URL and verify signing keys or fingerprints where provided. Do not disable signature verification to fix setup errors.
3. Refresh metadata or resolve a known package without installing it first. Report whether the source, signature, and requested artifact could each be verified.

## Reference index

Match the task or symptom to the descriptions below and open only the applicable local Markdown files.

<!-- Generated reference index. Run python scripts/build_index.py. -->

- [Project overview](references/index.md) — Choose a workflow, identify supported features, and check what the source review verified.
- [Apt](references/apt.md) — Configure the APT source and signing key before refreshing package metadata.
- [Dnf yum](references/dnf-yum.md) — Configure the RPM repository for DNF or YUM and verify its signing settings.
- [F droid](references/f-droid.md) — Add the Freetime F-Droid repository and verify its fingerprint.
- [Maven gradle](references/maven-gradle.md) — Configure the hosted Maven repository and resolve Gradle dependencies.
