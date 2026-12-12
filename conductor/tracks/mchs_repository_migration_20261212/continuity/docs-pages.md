# Rendered MCHS documentation continuity

Status: **published and independently verified on 12 December 2026**.

The receiving route is [https://edithatogo.github.io/dapane/mchs/](https://edithatogo.github.io/dapane/mchs/).
The successful [protected-main deployment](https://github.com/edithatogo/dapane/actions/runs/48958287657)
published `d28dfdb01a53e7cd3e1bdef451d16d1b3cfa4a98` after Pages was configured
to use GitHub Actions. The [independent verification](pages-published-verification.json)
checked both downloaded artifact ZIP digests, the complete 307-file build
manifest, the trusted build-receipt digest and eleven fresh anonymous public
samples. The public build receipt and the hosted readback match the independently
downloaded trusted artifacts. Later release/recipe/readiness changes do not
change this rendered provider documentation payload.

The earlier
[before-deployment HTTP receipt](pages-public-before.json) records the donor
`/mchs/` site returning HTTP 200 and both receiving routes returning HTTP 404.
The receiving repository's Pages setting was disabled at that initial
checkpoint. It is historical evidence, not the current availability result.

The root [MCHS documentation workflow](../../../../.github/workflows/mchs-docs.yml)
builds the imported Starlight site on relevant pull requests and main pushes.
Deployment requires an explicit manual `deploy: true` dispatch on Dapane `main`,
after the accepted migration is present and Pages is configured to use GitHub
Actions. Pull requests and ordinary pushes have read-only build permissions.
Only the dedicated deployment job has Pages and identity-token write permissions.
The nested donor workflow under `providers/mchs/.github/` remains inert.

## Earlier local preparation

The candidate uses the existing package lock: Astro 7.4.12, Starlight 0.42.8,
the existing link validator and versions plugin, with Node 24.24.0. Dependency
installation used `npm ci --ignore-scripts --no-audit --no-fund`. No package
manifest, lock, Markdown, MDX, historical schema identifier or numerical code
changed for the receiving Pages configuration.

The one provider configuration change sets the receiving site/base, repository
and edit links, and repairs rendered navigation. The inherited site included
root-relative links and source-relative links that did not resolve from its
rendered paths. The build now verifies each migrated target before rewriting
the rendered hyperlink, including the existing Conductor and ADR source paths.
It reuses the existing logo as the previously missing favicon and adds a route
alias for the existing error page so the version selector resolves. Original
versioned identifiers and historical issue/release/commit links retain their
meaning.

[The local build receipt](pages-local-build.json) records an **uncommitted
candidate over the named base revision**, with exact candidate/config/lock
digests. It is not a claim that this candidate has been published. The successful
build rendered 137 Astro routes; the error-page alias yields 138 HTML files.
The artifact verifier checked 9,994 local `href`/`src` path targets, required
guides and version pages, generated assets, canonical URLs, and exact public
schema bytes across 307 files. Fragment identifiers are not independently
qualified by that path check. Seven synthetic tests check valid staging/readback,
wrong revision, corrupted bytes, escaped paths, missing assets, changed schema,
wrong canonical links, donor current-source links, symlinks and recursive copy.
They also reject a self-consistent substitute public page and manifest that
falsely retains the expected source revision.

The Pages upload root contains **only `mchs/`**. GitHub serves that directory at
the repository's `/dapane/mchs/` route, so generated base-prefixed assets resolve.
This is a complete repository Pages artifact. The receiving root was absent at
the checkpoint; a future independent Dapane website must be composed into the
same artifact before deployment to preserve both sites.

## Initial publication and acceptance

1. Merge the reviewed migration and this workflow into protected `main` after
   the required checks pass. Build-only PR success does not qualify retirement.
2. In Dapane Settings → Pages, select **GitHub Actions** as the publishing source.
   This is the initial setting change; the workflow deliberately does not enable
   Pages or modify repository settings automatically.
3. Dispatch **MCHS documentation** on `main` with `deploy: true`. The workflow
   rebuilds the locked site, stages the fixed namespace and uploads the checked
   artifact before deployment. All external actions use observed immutable
   commit pins.
4. Require the deployment job's anonymous public readback to pass. The public
   `migration-build.json` identifies the exact dispatched receiving revision and
   contains artifact digests. Its SHA-256 must first match the trusted build job's
   same-run output; a claimed revision in an unbound public manifest is not
   sufficient. The verifier independently fetches the front door,
   2025/2026 pages, calculator reference, source-archive guide, CLI tutorial,
   public schema, sitemap, search runtime, one stylesheet and one JavaScript
   bundle. Their bytes must match the build receipt; the versioned schema digest
   must also match the checked-out receiving source. Public HTTP failures,
   unexpected redirects, an older receipt or changed bytes fail the job.
5. Preserve the `mchs-docs-public-<run-id>` receipt and the successful workflow
   URL in the migration evidence. Confirm the public front door is usable
   without donor access before marking this continuity gate complete.

The verification commands are also available for a reviewed local artifact:

```sh
python -m unittest discover -s tests/tooling -p test_mchs_docs.py -v
python scripts/verify_mchs_docs.py stage \
  --commit RECEIVING_COMMIT_SHA \
  --dist providers/mchs/docs-site/dist \
  --output NEW_EMPTY_STAGING_PATH \
  --receipt LOCAL_RECEIPT_PATH
python scripts/verify_mchs_docs.py verify-public \
  --commit PUBLISHED_RECEIVING_COMMIT_SHA \
  --expected-receipt-sha256 TRUSTED_BUILD_JOB_RECEIPT_SHA256 \
  --receipt PUBLIC_READBACK_RECEIPT_PATH
```

These checks establish documentation continuity. They do not promote native
release candidates, qualify clinical calculations, or resolve the independent
licence and source-distribution backlog.
