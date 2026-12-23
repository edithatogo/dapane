# Synthetic MOCA7 (CB/2025/128) Quotation Fixture Pack

Self-contained, zero-PII synthetic quotation fixtures modelling Queensland Health
MOCA7 (`CB/2025/128`, effective 2025-10-29, nominal expiry 2028-06-30) and HR
Policy C24 section 1 (motor vehicle allowance excluded from 12.75% super base).

No Rust core code or shared schema files are modified. Validate with:

```bash
target/release/dapane evaluate fixtures/moca7_qld/moca7_cb2025_128_l23_smo_0_40fte.json
target/release/dapane evaluate fixtures/moca7_qld/moca7_cb2025_128_roster_mix.json
```
