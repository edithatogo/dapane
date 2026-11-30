# dapane-core

`dapane-core` values resource use against dated quotations and allocates costs
with exact rational arithmetic. The caller supplies quantities, quotations and a
valuation policy. Reports retain exact values alongside rounded amounts and
allocation adjustments.

The report's engine version identifies the valuation implementation. It can
differ from the crate version when a release changes packaging or documentation.

## Use the library

Add the crate to a Rust project with `cargo add dapane-core`. Save the
[synthetic valuation request](https://raw.githubusercontent.com/edithatogo/dapane/main/fixtures/newborn-screening.json)
as `request.json`, then evaluate it.

```rust
fn main() -> Result<(), Box<dyn std::error::Error>> {
    let request = std::fs::read_to_string("request.json")?;
    let report = dapane_core::evaluate_json(&request)?;
    println!("{report}");
    Ok(())
}
```

Use `evaluate` for typed Rust requests. Both entry points return structured
errors with a code, message and request path.

- [Rust API reference](https://docs.rs/dapane-core/latest/dapane_core/)
- [JSON request and report contract](https://github.com/edithatogo/dapane/blob/main/docs/contract-v0.1.md)
