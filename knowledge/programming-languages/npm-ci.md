---
type: How-to Guide
title: Install locked npm dependencies in CI
description: Use npm ci and diagnose lockfile or configuration mismatches.
tags: [npm, javascript, ci]
status: draft
audience: Developers maintaining Node.js build pipelines
maintainer: unassigned
sources:
  - id: npm-ci
    title: npm CLI v11 ci command
    resource: https://docs.npmjs.com/cli/v11/commands/npm-ci
---

# Install locked npm dependencies in CI

Use `npm ci` in a disposable checkout when the project commits a
`package-lock.json` or `npm-shrinkwrap.json`. Run it from the directory
containing the project manifest and lockfile, using the npm version expected
by the project.[^npm-ci]

> [!IMPORTANT]
> `npm ci` removes an existing `node_modules` before installing. Use a CI
> workspace or another checkout where that directory can be rebuilt.[^npm-ci]

```bash
node --version
npm --version
npm ci
```

A successful run installs the project dependencies and leaves the manifest
and lockfile unchanged. If the manifest and lockfile disagree, npm exits
with an error.[^npm-ci]

## Diagnose an installation failure

| Symptom | Check |
| --- | --- |
| npm reports a missing lockfile | Confirm CI checked out the lockfile and is running in the project directory. [^npm-ci] |
| npm reports a manifest and lockfile mismatch | Update the lockfile with `npm install` in development, review the diff, and commit the manifest and lockfile together. [^npm-ci] |
| Installation works locally with special flags | Match tree-shaping options such as `legacy-peer-deps` or `install-links` in CI. npm recommends keeping required project settings in the committed project `.npmrc`. [^npm-ci] |
| Build tools are missing after a successful install | Check whether `NODE_ENV=production` or `omit=dev` omitted development dependencies. A build job that needs them can use `npm ci --include=dev`. [^npm-ci] |

## Verification

With Node.js 24.24.0 and npm 11.6.2 on Windows, a disposable fixture used
local packages with lifecycle scripts disabled. The clean install replaced
a stale file in `node_modules`, installed the development dependency, and
preserved the manifest and lockfile byte for byte. Adding a second local
dependency to the manifest without updating the lockfile caused npm to
reject the install. The fixture covered local dependency resolution.

## Related links

- [Bootstrap and bootstrapping](bootstrap-and-bootstrapping.md)
- [Programming languages](index.md)
- [Repository home](../../README.md)

[^npm-ci]: [npm CLI v11 ci command](https://docs.npmjs.com/cli/v11/commands/npm-ci).
