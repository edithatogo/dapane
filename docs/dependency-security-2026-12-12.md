# Serde dependency security maintenance

The existing [PR #140](https://github.com/edithatogo/dapane/pull/140) updates
`serde_json` to 1.0.157. Its first candidate left the native dependency inventory,
generated distribution notices and several standalone locks at the previous
version. The locked Serde 1.0.229 family was also reported as yanked.

This follow-up updates the Serde family to 1.0.230 and resolves serde_json 1.0.157
across the root, canonicalization, decision, Kairos, observed-event, C ABI and R
lockfiles. The canonicalization adapter's stale exact core requirement is
corrected from 0.1.0 to the actual local 0.1.1 package; its independent fingerprint
tests pass. No numerical formula, canonical format, source admission or release
permission changes.

The native inventory is regenerated from fetched Cargo metadata and the locked
archive checksums. Distribution notices are regenerated with the existing
authenticated-archive tool and copied to all three package notice files. The
updated Serde/serde_core declared Rust minimum is 1.71, below the pinned 1.99.1
toolchain. Declared component licences remain MIT OR Apache-2.0.

## Executed local qualification

| Check | Result |
| --- | --- |
| Native tests, locked and no default features | 87 passed |
| Standalone canonicalization tests | 5 passed |
| Standalone decision tests | 52 passed |
| C ABI tests | 5 passed |
| Release assurance | Policy validation and 67 tests passed |
| Cargo formatting and all-target Clippy | Passed |
| Fetched native dependency boundary | Passed; 41 registry packages |
| Generated notices check | Passed |

Exact lock and test-log digests are retained in the
[maintenance receipt](../conductor/tracks/serde_canonicalization_qualification_20261118/dependency-security-20261212.json).
These are local candidate results. Hosted PR qualification, the shared scanner
image repair and the protected merge remain separate gates. The R host itself
was not exercised by this local dependency check.
