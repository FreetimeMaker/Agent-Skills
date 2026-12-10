---
name: maven-gradle
description: "Configure the hosted Maven repository and resolve Gradle dependencies."
---

<!-- Freetime Docs (v2.x), https://docs.free-time.me/projects/repositories/maven-gradle/
     Copyright Freetime Maker; GPL-3.0; source revision cf4ab3acc8600eee91134e1ae5934f46d38e50d7. -->

# Maven/Gradle

## Libraries in the Maven repository

Use the case-sensitive `group:artifact` coordinate and append the version, for example `com.freetime:Core:4.1.0`.

| Library | Coordinate | Indexed versions | Purpose |
| --- | --- | --- | --- |
| [Browser](../../freetime-core/references/modules.md#modules-browser) | `com.freetime:Browser` | `4.1.0`, `4.0.2`, `4.0.1` | URL routing and reusable browser UI. |
| [Core](../../freetime-core/references/modules.md#modules-core) | `com.freetime:Core` | `4.1.0`, `4.0.2`, `4.0.1` | Shared models, preferences and platform helpers. |
| [Design](../../freetime-core/references/modules.md#modules-design) | `com.freetime:Design` | `4.1.0`, `4.0.2`, `4.0.1` | Material 3 theming and navigation UI. |
| [Donations](../../freetime-core/references/modules.md#modules-donations) | `com.freetime:Donations` | `4.1.0`, `4.0.2`, `4.0.1` | Donation targets and Compose UI. |
| [FreetimeWarn](../../freetime-core/references/modules.md#modules-freetimewarn) | `com.freetime:FreetimeWarn` | `4.1.0`, `4.0.2`, `4.0.1` | Warning dialogs and acknowledgement handling. |
| [Games](../../freetime-core/references/modules.md#modules-games) | `com.freetime:Games` | `4.1.0` | Shared game services API with a host-provided backend. |
| [Notifications](../../freetime-core/references/modules.md#modules-notifications) | `com.freetime:Notifications` | `4.1.0`, `4.0.2`, `4.0.1` | Local polling of public feeds and notification scheduling. |
| [Store](../../freetime-core/references/modules.md#modules-store) | `com.freetime:Store` | `4.1.0` | Client for the public Luma Store catalog, app details and ratings. |
| [Updater](../../freetime-core/references/modules.md#modules-updater) | `com.freetime:Updater` | `4.1.0` | Checks Android release metadata against an installed version. |

Source: the artifact-level `maven-metadata.xml` files in the [checked-in `com.freetime` repository tree](https://github.com/FreetimeMaker/Repoitories/tree/4425e1f01cfdc75d987186e01e4cbcb2e5b3f21e/maven/com/freetime). Metadata lists `4.1.0` as the release for all nine artifacts. Compared with `f05f334`, the original six retain both older versions; `Games`, `Store` and `Updater` are new. All nine local metadata files match the December 4 pin (`3b3211bc`). Artifact downloads and dependency resolution were not tested.

## Add the Maven repository

Add this entry to the existing `dependencyResolutionManagement.repositories` block in `settings.gradle.kts`. Keep the other repositories your project needs for dependencies:

```kotlin
maven("https://repo.free-time.me/maven/") {
    content { includeGroup("com.freetime") }
}
```

For example, a compatible Kotlin Multiplatform project can declare `implementation("com.freetime:Core:4.1.0")` in the relevant Gradle source-set dependencies. Check the [Freetime Core setup guide](../../freetime-core/references/getting-started.md) before changing a version pin or choosing a target.

For Maven, add the endpoint under `<repositories>` in `pom.xml`:

```xml
<repository>
  <id>freetime</id>
  <url>https://repo.free-time.me/maven/</url>
</repository>
```

Use the coordinates published for your target. Maven does not select Kotlin Multiplatform variants from Gradle `.module` metadata the way Gradle does.
