//! Synthetic research-domain replay using the existing pinned Kairos DES provider.
use dapane_core::{SourceAccess, Usage, evaluate_json};
use dapane_kairos_usage::{OccupancyRecipe, ProjectionError, prepare_usage, prepare_usage_batch};
use kairo_ecs_des::{
    CommittedUsageWindow, STAGED_USAGE_VERSION, StagedResourceRuntime, StagedUsageSource,
};
use kairo_ecs_types::SimTime;
use serde_json::{Value, json};
use std::num::NonZeroU128;

const REVISION: &str = "cdda89112575a42aa8c8e67868f61379ea35d05d";

fn tick(value: u128) -> SimTime {
    SimTime::from_ticks(value)
}

fn runtime(run: &str, scenario: &str) -> StagedResourceRuntime {
    StagedResourceRuntime::new_with_usage(StagedUsageSource {
        run: run.into(),
        scenario: scenario.into(),
        branch: "base".into(),
        engine_revision: REVISION.into(),
        model_revision: "synthetic-research-pathway-v1".into(),
        rng_revision: "deterministic".into(),
        time_unit: "hour".into(),
        ticks_per_time_unit: NonZeroU128::new(2).unwrap(),
    })
    .unwrap()
}

fn recipe<'a>(
    unit: &'a str,
    target: &'a str,
    valuation_unit: &'a str,
    quote_id: &'a str,
) -> OccupancyRecipe<'a> {
    OccupancyRecipe {
        quantity_unit: unit,
        time_unit: "hour",
        target,
        valuation_unit,
        quote_id,
        service_date: "2026-06-15",
        access: SourceAccess::Public,
    }
}

fn quote(id: &str, target: &str, unit: &str, amount: &str, basis: &str) -> Value {
    json!({
        "id": id, "kind": "resource_use", "target": target, "unit": unit,
        "amount": amount, "per_quantity": "1", "currency": "AUD",
        "price_year": 2026, "basis": basis, "components": ["synthetic-resource"],
        "valid_from": "2026-01-01", "valid_to": "2027-01-01", "known_from": "2026-01-01",
        "source": {"id":"invented-rate","version":"1","evidence":"synthetic","access":"public","validation":"unvalidated"}
    })
}

fn value(run: &str, usage: &[Usage], quotes: Vec<Value>, basis: &str) -> Value {
    let request = json!({
        "schema_version":"0.1", "run_id":run, "knowledge_cutoff":"2026-06-15",
        "policy": {"id":"invented-au-provider","version":"1","currency":"AUD",
            "price_year":2026,"perspective":"provider","basis":basis,
            "rounding":{"scale":2,"mode":"half_even"}},
        "quotes":quotes, "usage":usage
    });
    serde_json::from_str(&evaluate_json(&request.to_string()).unwrap()).unwrap()
}

fn queued_bed_windows() -> (
    CommittedUsageWindow,
    CommittedUsageWindow,
    CommittedUsageWindow,
) {
    let mut sim = runtime("rare-venomics-draw-0", "invented-care-pathway");
    let first = sim.spawn_actor().unwrap();
    let second = sim.spawn_actor().unwrap();
    let bed = sim.create_resource_with_unit(1, "bed").unwrap();
    let a = sim.submit(bed, first, tick(1)).unwrap();
    let b = sim.submit(bed, second, tick(2)).unwrap();
    assert_eq!(sim.run_for(2).unwrap(), 2);
    assert!(sim.request(b).unwrap().lease.is_none());
    sim.release(sim.request(a).unwrap().lease.unwrap(), tick(4))
        .unwrap();
    assert_eq!(sim.run_for(1).unwrap(), 1);
    sim.release(sim.request(b).unwrap().lease.unwrap(), tick(6))
        .unwrap();
    assert_eq!(sim.run_for(1).unwrap(), 1);
    let whole = sim.committed_usage(bed, tick(0), tick(6)).unwrap();
    let left = sim.committed_usage(bed, tick(0), tick(4)).unwrap();
    let right = sim.committed_usage(bed, tick(4), tick(6)).unwrap();
    (whole, left, right)
}

#[test]
fn rare_venomics_fifo_resource_use_is_exact_and_price_independent() {
    let (whole, left, right) = queued_bed_windows();
    let mapping = recipe("bed", "observation-bed", "bed-hour", "bed-rate");
    assert_eq!(whole.version, STAGED_USAGE_VERSION);
    assert_eq!(whole.occupied_unit_ticks, 5);
    assert_eq!(left.occupied_unit_ticks + right.occupied_unit_ticks, 5);
    assert_eq!(whole.occupancy.len(), 2);
    // The second actor waits: its actual admission is tick 4, not submission tick 2.
    assert_eq!(whole.occupancy[1].admission.at, tick(4));
    assert_eq!(
        whole.occupancy[0].release.unwrap().event,
        whole.occupancy[1].admission.event
    );
    let usage = prepare_usage_batch(&[(&whole, &mapping)]).unwrap();
    let split = prepare_usage_batch(&[(&right, &mapping), (&left, &mapping)]).unwrap();
    let price = quote(
        "bed-rate",
        "observation-bed",
        "bed-hour",
        "80",
        "financial_cost",
    );
    let financial = value(
        "rv-financial",
        &usage,
        vec![price.clone()],
        "financial_cost",
    );
    assert_eq!(financial["totals"]["rounded"], "200.00");
    assert_eq!(
        value("rv-split", &split, vec![price], "financial_cost")["totals"]["rounded"],
        "200.00"
    );
    let economic = value(
        "rv-economic",
        &usage,
        vec![quote(
            "bed-rate",
            "observation-bed",
            "bed-hour",
            "100",
            "economic_cost",
        )],
        "economic_cost",
    );
    assert_eq!(economic["totals"]["rounded"], "250.00");
    assert_eq!(
        financial["lines"][0]["use_id"],
        economic["lines"][0]["use_id"]
    );
    assert_ne!(financial["output_digest"], economic["output_digest"]);
    for (slice, row) in whole.occupancy.iter().zip(&usage) {
        let locator = row.source.locator.as_ref().unwrap();
        assert!(locator.contains(&format!(
            "admission {}:{}",
            slice.admission.event.index, slice.admission.event.generation
        )));
        let release = slice.release.unwrap();
        assert!(locator.contains(&format!(
            "release {}:{}",
            release.event.index, release.event.generation
        )));
    }
}

#[test]
fn digital_equity_atomic_staff_and_terminal_capacity_are_valued_separately() {
    let mut sim = runtime("digital-equity-draw-0", "invented-access-pathway");
    let actor = sim.spawn_actor().unwrap();
    let staff = sim.create_resource_with_unit(2, "staff").unwrap();
    let terminal = sim.create_resource_with_unit(1, "terminal").unwrap();
    let s = sim.submit_quantity(staff, actor, tick(1), 2).unwrap();
    let t = sim.submit(terminal, actor, tick(1)).unwrap();
    assert_eq!(sim.run_for(2).unwrap(), 2);
    sim.release(sim.request(s).unwrap().lease.unwrap(), tick(4))
        .unwrap();
    sim.release(sim.request(t).unwrap().lease.unwrap(), tick(5))
        .unwrap();
    assert_eq!(sim.run_for(2).unwrap(), 2);
    let sw = sim.committed_usage(staff, tick(0), tick(5)).unwrap();
    let tw = sim.committed_usage(terminal, tick(0), tick(5)).unwrap();
    assert_eq!(sw.occupied_unit_ticks, 6);
    assert_eq!(tw.occupied_unit_ticks, 4);
    let sm = recipe("staff", "staff-time", "staff-hour", "staff-rate");
    let tm = recipe(
        "terminal",
        "terminal-time",
        "terminal-hour",
        "terminal-rate",
    );
    let usage = prepare_usage_batch(&[(&sw, &sm), (&tw, &tm)]).unwrap();
    let reversed = prepare_usage_batch(&[(&tw, &tm), (&sw, &sm)]).unwrap();
    assert_eq!(
        serde_json::to_value(&usage).unwrap(),
        serde_json::to_value(reversed).unwrap()
    );
    let report = value(
        "de-financial",
        &usage,
        vec![
            quote(
                "staff-rate",
                "staff-time",
                "staff-hour",
                "60",
                "financial_cost",
            ),
            quote(
                "terminal-rate",
                "terminal-time",
                "terminal-hour",
                "10",
                "financial_cost",
            ),
        ],
        "financial_cost",
    );
    assert_eq!(report["totals"]["rounded"], "200.00");
}

#[test]
fn one_batch_refuses_overlapping_windows_and_mixed_executions() {
    let (whole, left, right) = queued_bed_windows();
    let mapping = recipe("bed", "observation-bed", "bed-hour", "bed-rate");
    // Individually valid windows can overlap: the single-window API is not a
    // batch accounting gate, and the legacy route remains available.
    assert!(prepare_usage(&whole, &mapping).is_ok());
    assert!(prepare_usage(&left, &mapping).is_ok());
    assert_eq!(
        prepare_usage_batch(&[(&whole, &mapping), (&left, &mapping)]),
        Err(ProjectionError::InconsistentWindow)
    );
    assert_eq!(
        prepare_usage_batch(&[(&left, &mapping), (&left, &mapping)]),
        Err(ProjectionError::InconsistentWindow)
    );
    let mut other = right.clone();
    other.source.run = "different-execution".into();
    assert_eq!(
        prepare_usage_batch(&[(&left, &mapping), (&other, &mapping)]),
        Err(ProjectionError::InconsistentWindow)
    );
    let mut changed_scale = right.clone();
    changed_scale.source.ticks_per_time_unit = NonZeroU128::new(3).unwrap();
    assert_eq!(
        prepare_usage_batch(&[(&left, &mapping), (&changed_scale, &mapping)]),
        Err(ProjectionError::InconsistentWindow)
    );
}
