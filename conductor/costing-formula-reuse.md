# Reusing costing formulas across Dapane

Plan and local qualification, 29 November 2026. Source baseline [Dapane main at b6aa4fa](https://github.com/edithatogo/dapane/tree/b6aa4fae15a2b87654f9eab779fda19d24772fb9).

Apply the genomics approach to workforce, hospital reimbursement, newborn
screening and fiscal valuation. CareOps uses the resulting requests and reports.
The first implementation should translate one dated workforce case. A CPU
charge from Cobra is the next candidate for the same valuation path.

## Formula families

1. **Select inputs.** Bind the source row or record, release, applicability and
   valuation time. Retain the effective interval and knowledge cutoff as
   separate inputs. Variation comes from provider rules such as award and
   classification, tariff edition, batch membership and fiscal account.
   [Provider boundaries](../docs/provider-boundaries.md) · [Interval selection](../docs/interval-contract-v0.1.md#explicit-selection-and-parent-identity)
2. **Value exact quantities.** Convert duration or counts to the quote's
   units, then calculate `quantity × quoted amount / quote unit basis`.
   Labour hours, CPU time and weighted hospital activity all fit this formula.
   A percentage adjustment is `eligible base × declared rate`. Preserve its
   qualifying components and rounding point. Keep the calculation of those
   inputs with the provider that owns them.
   [Point valuation contract](../docs/contract-v0.1.md) · [Rust evaluator](../crates/dapane-core/src/lib.rs)
3. **Aggregate and allocate.** Sum each booked line once under its currency,
   price year, perspective and valuation basis. A complete pool uses
   `rounded pool × recipient weight / sum of weights`, with stable
   largest-remainder allocation in minor units. Instrument capacity uses
   `pool × known use / available capacity`, retains an unallocated balance
   and carries unknown shares explicitly. A reporting ratio uses the ledger
   for its declared scope and a defined denominator. For the newborn fixture,
   a zero denominator yields a null ratio.
   [Full-pool implementation](../crates/dapane-core/src/lib.rs) · [Capacity contract](../docs/contract-v0.2.md#allocation-and-conserving-remainder) · [Newborn reference ratios](../fixtures/newborn-qld-nbs/README.md#independent-exact--rounded-comparison-5-cases)
4. **Apply time at the correct level.** Segmented costing prices each exposure
   against the rate in force and sums the segments. The workforce provider
   already segments timestamped exposure. Dapane's date-based interval
   evaluator handles day-level source changes. Fiscal valuation discounts
   each signed flow with `(1 + effective rate)^(-step)`. The same fiscal
   helper handles different rate roles and step conventions. The domain
   supplies timing, sign, perspective and role.
   [Interval contract](../docs/interval-contract-v0.1.md) · [Fiscal implementation](../adapters/decision_draws/src/fiscal.rs)

```text
Source selection and applicability
├── Valued lines
│   ├── Unit valuation · quantity × quote amount / unit basis
│   │   ├── Point exposure · labour, CPU use, weighted activity
│   │   └── Split exposure · price each dated segment
│   ├── Declared adjustment · eligible base × rate
│   └── Rollups
│       ├── Direct totals by booked line
│       ├── Full pool · weights and conserving remainder
│       ├── Capacity pool · recorded capacity and residual
│       └── Reporting ratio · total / scoped denominator
├── Signed flow and discount schedule
│   └── discount by rate role and step → perspective or cohort totals
└── Supplied payment
    └── carry the observation with its source and payment basis
```

The same equation can serve several providers. A computed value can be shared
only when its actual inputs, units, scenario, source identity, period, basis
and rounding point agree. Keep distinct output and membership identities even
when values match. Use the current exact JSON contract for native valuation,
allocation and discounting. Reuse the provider's existing adjustment recipe
where its eligibility, inputs and rounding agree. Add a row alongside each
translated fixture recording the source formula or field, matched family,
differing inputs, rounding point and expected result.

## Implementation order

### 1. Workforce and the HWCC rehearsal

- Start with the maintained provider's `cost_dated_quantities` and one frozen
  wage case that crosses a rate boundary. The current rows and component totals
  each multiply the rates by hours. The grand total separately multiplies the
  sum of rates by hours. Extend the existing quote-binding adapter for admitted
  components. Feed already segmented exact hours and bound rates to Dapane.
  Build the rows and both rollups from the resulting exact line values. Keep
  eligibility, pay inclusions and coverage decisions in the workforce provider.
  Transfer the admitted quote and quantity as exact JSON between the qualified
  environments.
  [Current workforce implementation](https://github.com/edithatogo/microcosting_healthworkforce/blob/895115fc038b63d09b3b56194f29cb95c05a05b9/microcosting_healthworkforce/costing.py) · [Existing quote export](https://github.com/edithatogo/microcosting_healthworkforce/blob/895115fc038b63d09b3b56194f29cb95c05a05b9/docs/dapane_consumer.md)
- Compare each dated segment's source, exact exposure, exact value and
  component membership. Compare both rollups and the displayed amounts at
  each engine's declared rounding grain. Include a fractional hour, a gap or
  expired rate and a duplicate loaded component. Qualify the opt-in path
  against the old entry point before converting another caller.
- Locate the private HWCC wage rehearsal receipt or restore the predecessor
  refs and pinned dependencies for a replay. Check the original dated
  workbook and distinguish employment-rule gaps from numerical differences
  before broadening the migration.
  [HWCC consolidation record](../docs/release-consolidation.md#candidate-disposition)

### 2. Cobra CPU costing

- The retained implementation prices trace seconds as hours against a CPU
  quote. Freeze one authorised trace and a dated quote, and establish the
  trace field's meaning and the quote's basis before mapping them. For an
  hourly price applied to seconds, send the exact measured seconds and bind
  the quoted amount per 3,600 seconds. Record any precision already lost
  in the input. Carry invoice and manual amounts with their source identities.
- Compare one priced trace, true zero use, absent pricing and any applicable
  core-count convention. Record the legacy missing-rate outcome and the
  native missing-quote error explicitly. The first slice is one trace into
  one native report. The retained implementation has been inspected at source
  level and the replay still needs the selected trace and quote.
  [Cobra consolidation record](../docs/release-consolidation.md#candidate-disposition)

### 3. Extend the existing consumers one source at a time

| Consumer | Next translation | Focused acceptance |
| --- | --- | --- |
| MCHS/Atlas hospital reimbursement | Map one nominated tariff or funding edition through the existing adapter. Reuse the same native valuation for an activity weight or a measured resource quantity. Carry supplied payments as observations. | Match the edition, eligibility and precise charge/funding amounts against the source. Verify separate funding, tariff, resource and payment views, including rejection when the basis or edition is invalid. [Adapter](../adapters/mchs_sources/README.md) |
| Newborn screening | Qualify one further costing stage from admitted time, rates or expenses. Reuse direct booking, batch allocation or the existing capacity allocation according to the source. | Check exact stage and infant totals, failed or partial batches, repeated attempts, unknown capacity and zero cohort counts. Preserve membership for each denominator. The public reference pack prices a bounded labour slice and lists the further source gaps. [Reference pack](../fixtures/newborn-qld-nbs/README.md) · [Synthetic fixtures](../fixtures/newborn-synthetic/README.md) |
| Tobacco and fiscal policy | Keep the existing exact discount helper. If a real comparison spends material time repeating it, evaluate a factor once per matching rate role, effective rate source, step convention and step within the comparison. | Measure before and after. Compare the full NZ and AU results, including signed transfers, perspective totals, subgroup weights and draw keys. Confirm that request order leaves the same rows and wire output wherever the existing contract promises that behavior. [Fiscal tests](../adapters/decision_draws/tests/fiscal.rs) · [Fiscal verification](tracks/tobac_regulatory_fiscal_valuation_20261110/VERIFICATION.md) |
| CareOps delivery | Reuse the exact request and native report from each admitted source case in the existing manual exchange. Use the report's values for displays and exports. | Compare the request, report and receipt identities after a local file round trip. Verify handling of a changed or missing report and explicit nulls. [Manual exchange implementation](../power_platform/manual_exchange.py) · [Delivery review](tracks/power_platform_20261108/review.md) |

## Evidence and stopping point

The focused local replay used installed Dapane 0.1.0 on Python 3.15.1.
The synthetic workforce fixture gave an exact 30. Newborn synthetic
allocation gave 150 total and infant totals of 60 and 90. The reference
labour batch gave `1612303/60000` exactly and the missing-capacity fixture
retained 100.00 unallocated. MCHS/Atlas reproduced 42.50 funding, 50.00 tariff
and 15.00 resource cost, with a separately supplied payment of 40.00. The
prepared CareOps request gave 150.00 through native valuation. The focused
fiscal command `cargo test --locked --manifest-path adapters/decision_draws/Cargo.toml --test fiscal`
passed all 34 tests with local Rust 1.100.1.
[Workforce fixture](../fixtures/workforce.json) · [Newborn allocation](../fixtures/newborn-screening.json) · [Newborn labour](../fixtures/newborn-qld-nbs/qld-nbs-full-batch-6.json) · [Unknown capacity](../fixtures/newborn-synthetic/capacity-unknown.json) · [MCHS/Atlas views](../adapters/mchs_sources/fixtures/parallel-views.json) · [CareOps input](../power_platform/fixtures/manual-input.json)

For each implementation slice, run both existing and translated paths against a
frozen input and an independent expected result. Compare exact values, rounded
values at their declared grain, identities and applicable missing-input states
and errors. Check the installed entry point. In its review, count duplicate
valuations removed and measure runtime only when a performance claim is useful.
Stop generalising once the next source is expressible through the current
adapter and uses one native calculation for each distinct value.

## First implementation results

| Slice | Verified outcome |
| --- | --- |
| Workforce | The dated provider path keeps timestamp segmentation and amounts exact. Two segments with two components each previously performed ten price multiplications across the rows and totals. The shared ledger uses four. The installed native case matched the provider result at `190/3` AUD, with `63.33` AUD in the native rounded report. |
| Cobra | The retained calculator and installed Dapane both displayed USD `0.01` for a four-second test trace using a supplied USD `12.50` hourly quote. The native exact result is `1/72` USD. Zero measured use gave zero in both. The native path rejects a missing quote, which the legacy calculator treated as zero. [Synthetic exact request](../fixtures/cobra/cpu-request.json) |
| MCHS/Atlas | The 2025–26 IHACPA quote of AUD `7258` per NWAU entered the existing adapter as an exact, source-pinned scalar. With the published illustrative weight `0.7421`, native valuation gave `5386.1618` AUD and rounded to `5386.16`. The published example uses whole dollars and gives `5386`. The activity projection is an illustrative input. [Source-pinned bundle](../adapters/mchs_sources/fixtures/ihacpa-nep-2025-26.json) · [IHACPA example](https://www.ihacpa.gov.au/news/ihacpa-releases-national-efficient-price-and-national-efficient-cost-determinations-2025-26) |
| Newborn screening | A further accession labour scenario used the existing admitted Queensland HP3.1 reference with two assumed minutes per attempt. Three attempts across two infants produced an exact AUD `4.60658` and a line-rounded total of `4.62`. The repeat remained a separate booking attributed to the same infant. The assumed minutes are an explicit scenario input. [Accession request](../fixtures/newborn-qld-nbs/accession/labour.json) |
| CareOps | The manual file exchange accepted the accession request and returned the native AUD `4.62` in the imported summary with the verified bundle identity. The regression suite also exercised missing inputs, a changed report and incomplete capacity. [Local exchange tests](../power_platform/test_manual_exchange.py) |
| Fiscal | All 34 NZ/AU fiscal tests passed. The existing discount helper covers the shared arithmetic. A measured hotspot would justify a separate performance change. [Fiscal tests](../adapters/decision_draws/tests/fiscal.rs) |
| HWCC | The private clone recovered the seven remote branches and checked out the recorded Conductor submodule. The historical wage replay needs the exact original workbook or a frozen case receipt with the source amounts and expected outputs. [Consolidation requirements](../docs/release-consolidation.md#candidate-disposition) |
