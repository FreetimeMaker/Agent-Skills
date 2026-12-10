---
name: all-api
description: "Integrates All API clients and diagnoses routing, Supabase authentication, OAuth callbacks, and response contracts."
---

# All API

## Project context

All API is the Express backend for shared Freetime Maker services. A separate Next.js frontend provides account and dashboard functionality; its `/api/*` routes are not backend mounts.

## Workflow

Use the bundled documentation below. Check the project overview for its source review: a source declaration does not establish release availability or live deployment.

1. Identify the deployed base URL, API version, and feature before selecting a route; verify method and response shape in the API reference.
2. Distinguish generic and Luma Supabase access tokens from forge tokens and webhook secrets. Verify the intended Supabase project and redirect allowlists; keep privileged credentials server-side.
3. Start with a read-only request, then test protected operations with an authorized test account. Report status and response shape without exposing tokens.

## Reference index

Match the task or symptom to the descriptions below and open only the applicable local Markdown files.

<!-- Generated reference index. Run python scripts/build_index.py. -->

- [Project overview](references/index.md) — Choose a workflow, identify supported features, and check what the source review verified.
- [Api reference](references/api-reference.md) — Look up route methods, versioned paths, request and response fields, and status codes.
- [Authentication](references/authentication.md) — Choose the correct Supabase, forge, or server credential and diagnose OAuth callbacks or linked identities.
- [Development](references/development.md) — Set up the source checkout, configure dependencies, and run the documented build or tests.
- [Getting started](references/getting-started.md) — Check prerequisites, install or build the project, and verify the first working result.
- [Troubleshooting](references/troubleshooting.md) — Match an observed failure to its likely cause and follow the documented checks.
- [Using the api](references/using-the-api.md) — Make versioned API requests and interpret response envelopes, pagination, and errors.
