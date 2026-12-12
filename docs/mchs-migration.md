# Moving MCHS to Dapane

Decision: **12 December 2026**. Source migration is in progress in
[PR #141](https://github.com/edithatogo/dapane/pull/141).
The [migration track](../conductor/tracks/mchs_repository_migration_20261212/index.md)
owns implementation and the separate privacy/archive decision.

## What moves

The maintained NWAU provider is under [providers/mchs](../providers/mchs/README.md).
It remains a standalone package and a separate Rust workspace. Its existing
Python imports (`nwau_py`), command names (`funding-calculator`, `mchs-mcp`,
`mchs-mcp-http`), Rust crates, contracts and calculator support boundaries are
preserved. Dapane's core continues to value explicit quantities and quotations;
the provider owns classification and funding equations. The
[existing adapter](../adapters/mchs_sources/README.md) remains optional.

The new Go module path is
`github.com/edithatogo/dapane/providers/mchs/bindings/go`. A source path change
is not a published tagged Go release. The old tagged module and other historical
packages need public recovery before MCHS can become private.

## Install from the receiving source

Use CPython 3.15.2. From a checked-out Dapane revision containing the migration:

```sh
uv build --wheel --out-dir /tmp/mchs-wheels providers/mchs
uv venv --python 3.15.2 /tmp/mchs-consumer
uv pip install --python /tmp/mchs-consumer/bin/python --only-binary=:all: --require-hashes -r providers/mchs/requirements-runtime-cp315-linux.txt
uv pip install --python /tmp/mchs-consumer/bin/python --no-deps --no-index /tmp/mchs-wheels/nwau_py-0.2.2-py3-none-any.whl
cd /tmp
/tmp/mchs-consumer/bin/funding-calculator --help
/tmp/mchs-consumer/bin/funding-calculator interop contract
```

The existing distribution version identifies the preserved Python package; this
source migration does not overwrite a registry release. Record the receiving Git
revision and wheel SHA-256 when using an unreleased build. The native PyO3 mixed
wheel has a pre-existing normalised distribution-name collision with the Python
package; native release publication remains a separate gate.

The additive Linux/CPython 3.15 runtime lock preserves the donor's runtime pins
except NumPy 2.4.6 → 2.5.5 and PyYAML 6.0.3 → 6.0.4, which supply the required
binary wheels. The inherited universal `uv.lock` and its optional developer
privacy-tooling constraints are retained unchanged. This runtime lock does not
qualify those optional development groups or other operating systems.

## Historical source data

The raw source archive and original Excel workbook remain external, following
[MCHS ADR 0001](../providers/mchs/docs/adr/0001-source-archive-storage.md). The
complete [source manifest](../conductor/tracks/mchs_repository_migration_20261212/source-manifest.json)
records every original Git object, content digest, size and disposition. Keep
third-party source licences and validation status attached to each source pack.

For an authorised restored source tree, set `NWAU_SOURCE_ROOT` to the directory
containing `archive/sas/` and `excel_calculator/data/`. Explicit `--ref-dir` or
API `base_dir` arguments take precedence. An explicitly configured missing or
invalid source root fails; it must not fall back to unrelated working-directory
data. With no environment setting, legacy relative paths retain their behaviour.

Synthetic fixtures qualify only their stated equations and interfaces. They do
not substitute for real pricing tables, classification editions, SAS/Excel
comparisons or readmission model files. Missing official inputs remain missing.

## Source integrity and qualification

```sh
python scripts/verify_mchs_migration.py
python scripts/verify_mchs_migration.py --source-checkout /path/to/original/mchs
python -m unittest discover -s tests/tooling -p test_mchs_migration.py -v
```

The first command checks the receiving files, declared changes, executable bits
and exclusions without reading or fetching MCHS. The optional source check also
matches the complete inventory against the frozen original Git tree. The
dedicated MCHS provider workflow separately builds a wheel and runs installed
synthetic behaviour and native checks. Source hashes establish identity, not
source validity or runtime parity.

Imported donor workflows are nested under `providers/mchs/.github/` as historical
records. Dapane does not execute those publish/deploy workflows. New publication
must use deliberately migrated registry/release configuration and exact-source
qualification.

## Licences and operational records

The imported provider retains its MIT root licence, Apache-2.0 Rust declarations
and component notices. The previously recorded native redistribution discrepancy
in [Dapane #142](https://github.com/edithatogo/dapane/issues/142) (originally MCHS #432) remains an open
release gate. Dapane's root Apache licence does not change these statements.

Operational screenshots are retained only in the donor. Tenant-specific values
in copied Power Platform records are replaced by synthetic placeholders. Those
copies are historical, non-deployable context; they do not attest to a Dapane
tenant deployment. Original identities remain available only through the
retained donor and its source digests.

## When MCHS can be retired

Read the live [verification and readiness receipt](../conductor/tracks/mchs_repository_migration_20261212/verification.md).
Both flags start false and change only after the corresponding evidence exists.

| Gate | Required evidence |
| --- | --- |
| Receiving source | Reviewed PR merged and current required security/privacy checks passed |
| Installation | Fresh Dapane-only build/install, supported interfaces and native/provider replay verified |
| Source recovery | Required external source packs restored and checked against retained hashes |
| Open work and history | Issues, discussions, every retained branch/tag and recovery locations accounted for |
| Public distribution | Releases, Conan/vcpkg URLs, Go tags, docs and registry/source links have working public successors |
| Final donor readback | No unreviewed donor changes or consumers still needing the repository |

Archiving a public donor preserves access to its public historical source and
downloads. Making it private changes that access. Accordingly, readiness to
archive and readiness to make private are recorded separately. Do not perform
either while the receipt says false. The owner retains the settings decision.
