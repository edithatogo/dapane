#!/usr/bin/env python3
"""Qualify installed consumers and the separate Workforce expense ledger.

Native Dapane valuation stays in the Rust engine. The Workforce-only expense
check calls its own ledger; it does not add a reimbursement rule to Dapane.
This is verification tooling, not an alternative costing implementation.
Expected values are independently specified constants. Generated requests,
workbook observations and reports stay in the caller's temporary output directory.
"""

from __future__ import annotations

import argparse
import copy
import importlib
import importlib.machinery
import importlib.metadata
import importlib.util
import json
import subprocess
import sys
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
from fractions import Fraction
from pathlib import Path


def exact(value):
    """Read a report's exact rational for comparison with an independent oracle."""
    return Fraction(int(value["numerator"]), int(value["denominator"]))


def installed(module_name, distribution_name, source_root):
    """Require an independently installed distribution, never a source-tree import."""
    module = importlib.import_module(module_name)
    distribution = importlib.metadata.distribution(distribution_name)
    location = Path(module.__file__).resolve()
    installation = Path(distribution.locate_file("")).resolve()
    assert location.is_relative_to(installation), (module_name, location, installation)
    assert not location.is_relative_to(source_root.resolve()), (module_name, location)
    return module


def native_parity(request, cli, report):
    """Compare the complete installed Python report with the native CLI report."""
    result = subprocess.run(
        [str(cli), "evaluate", "-"],
        input=json.dumps(request, allow_nan=False),
        text=True,
        capture_output=True,
        check=True,
    )
    assert json.loads(result.stdout) == report


def rejected(operation, code=None):
    """A negative case cannot pass by returning a partial or missing result."""
    try:
        operation()
    except ValueError as error:
        if code is not None:
            assert getattr(error, "code", None) == code, str(error)
    else:
        raise AssertionError("Expected a rejected request")


def native_boundary(args):
    """Exercise actual extension loading, retained ownership and exact transport."""
    dapane = installed("dapane", "dapane", args.dapane_root)
    native = installed("dapane._native", "dapane", args.dapane_root)
    assert any(
        native.__file__.endswith(suffix) for suffix in importlib.machinery.EXTENSION_SUFFIXES
    )
    request = json.loads((args.dapane_root / "fixtures/subcent-allocation.json").read_text())
    before = copy.deepcopy(request)
    report = dapane.evaluate(request)
    assert request == before
    assert [share["rounded"] for share in report["allocations"][0]["shares"]] == [
        "0.02",
        "0.02",
        "0.01",
    ]
    assert report["totals"]["rounded"] == "0.05"
    native_parity(request, args.cli, report)
    return dapane


def verify_dated_workforce(args, adapter):
    """Check two source-backed overtime hours on either side of a pay-rate change."""
    costing = importlib.import_module("microcosting_healthworkforce.costing")
    case = json.loads(
        (args.dapane_root / "fixtures/workforce/ma000027-dated-overtime.json").read_text(
            encoding="utf-8"
        )
    )
    release = costing.CostRelease.model_validate_json(json.dumps(case["release"]))
    quantities = tuple(
        costing.DatedResourceUse.model_validate_json(json.dumps(row)) for row in case["quantities"]
    )
    policy = adapter.DapaneDatedPolicy(
        release.release_id,
        date.fromisoformat(case["knowledge_cutoff"]),
        case["price_year"],
    )
    result, report = adapter.evaluate_dated_dapane(release, quantities, policy)
    assert result == costing.cost_dated_quantities(release, quantities)
    expected = case["expected_hours"]
    assert len(result.ledger.rows) == len(expected)
    for row in result.ledger.rows:
        hour = expected[row.activity_id]
        assert row.source_id == hour["source_id"]
        assert Fraction(row.exact_hours_numerator, row.exact_hours_denominator) == 1
        assert sum(Fraction(value) for value in row.components.values()) == Fraction(
            hour["published_hour"]
        )

    expected_lines = {
        (activity, component): (Fraction(hour[component]), hour[component], hour["source_id"])
        for activity, hour in expected.items()
        for component in ("base_salary", "overtime_premium")
    }
    sources_by_quote = {quote["id"]: quote["source"]["id"] for quote in report["quote_snapshots"]}
    assert len(report["lines"]) == len(expected_lines)
    assert {
        (line["source"]["id"], line["components"][0]): (
            exact(line["exact"]),
            line["rounded"],
            sources_by_quote[line["quote_id"]],
        )
        for line in report["lines"]
    } == expected_lines
    assert exact(report["totals"]["exact"]) == Fraction(case["expected_total"])
    assert report["totals"]["rounded"] == case["expected_total"]
    assert {
        quote["source"]["id"]: quote["source"]["content_digest"]
        for quote in report["quote_snapshots"]
    } == {source.source_id: "sha256:" + source.sha256 for source in release.sources.records}
    (args.output / "workforce-dated-overtime.json").write_text(
        json.dumps(report, sort_keys=True), encoding="utf-8"
    )

    boundary = costing.DatedResourceUse.model_validate_json(json.dumps(case["boundary_quantity"]))
    split, split_report = adapter.evaluate_dated_dapane(release, (boundary,), policy)
    assert split == costing.cost_dated_quantities(release, (boundary,))
    assert [
        Fraction(row.exact_hours_numerator, row.exact_hours_denominator)
        for row in split.ledger.rows
    ] == [Fraction(1, 3), Fraction(2, 3)]
    assert exact(split_report["totals"]["exact"]) == Fraction(11453, 300)
    assert split_report["totals"]["rounded"] == "38.18"


def verify_sa_quote_parity(
    args,
    adapter,
    dapane,
    release,
    quantities,
    *,
    target,
    unit,
    component_basis,
    digest,
    total,
    rounded,
    expected_lines,
):
    """Export reviewed fictional quantities and compare both native entry points."""
    bindings = tuple(
        adapter.DapaneQuoteBinding(
            provider_quote_id=quote.quote_id,
            quote_id=quote.quote_id,
            target=target,
            unit=unit,
            per_quantity="1",
            components=(quote.component,),
            component_basis=component_basis,
            price_year=2022,
        )
        for quote in release.quotes
    )
    artifact = adapter.export_dapane_quotes(release, bindings)
    encoded = json.dumps(artifact, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    assert adapter.load_dapane_quotes_json(encoded, expected_sha256=digest) == artifact
    options = {
        "expected_sha256": digest,
        "run_id": target,
        "knowledge_cutoff": date(2026, 12, 4),
    }
    packet = adapter.build_dapane_request(encoded, quantities, **options)
    before = copy.deepcopy(packet)
    report = dapane.evaluate(packet)
    assert packet == before
    assert report == adapter.evaluate_dapane(encoded, quantities, **options)
    assert exact(report["totals"]["exact"]) == total
    assert report["totals"]["rounded"] == rounded
    assert len(report["lines"]) == len(expected_lines)
    assert {
        line["source"]["id"]: exact(line["exact"]) for line in report["lines"]
    } == expected_lines
    native_parity(packet, args.cli, report)
    return report


def verify_sa_recall_vehicle(args, adapter, dapane):
    """Carry reviewed fictional recall distances through the native engine."""
    recall = importlib.import_module("microcosting_healthworkforce.sa_recall_vehicle")
    quotes = importlib.import_module("microcosting_healthworkforce.unit_quotes")
    example = args.provider_root / "examples/unit_quotes"
    release = quotes.UnitQuoteRelease.model_validate_json(
        (example / "sa_recall_vehicle_release.json").read_bytes()
    )
    request = recall.SaRecallVehicleRequest.model_validate_json(
        (example / "sa_recall_vehicle_request.json").read_bytes()
    )
    selection = recall.price_sa_recall_vehicle(release, request)
    assert selection.distance_bases == ("actual_shortest", "deemed")
    quantities = tuple(row.quantity for row in selection.prices.rows)
    assert tuple(quantity.quantity for quantity in quantities) == (Fraction(12), Fraction(17, 2))
    assert selection.prices.total == Fraction(403, 20)
    report = verify_sa_quote_parity(
        args,
        adapter,
        dapane,
        release,
        quantities,
        target="fictional-sa-recall-vehicle",
        unit="km",
        component_basis="Fictional reviewed private-vehicle mileage",
        digest="c849247c2cc50f09a3bcb252da6c754360102f22811c215c60bf940bc2606e14",
        total=selection.prices.total,
        rounded="20.15",
        expected_lines={row.quantity.quantity_id: row.cost for row in selection.prices.rows},
    )
    (args.output / "workforce-sa-recall-vehicle.json").write_text(
        json.dumps({"distance_bases": selection.distance_bases, "report": report}, sort_keys=True),
        encoding="utf-8",
    )


def verify_sa_medicare_recall(args, adapter, dapane):
    """Price provider-selected item factors without relabelling the item counts."""
    recall = importlib.import_module("microcosting_healthworkforce.sa_medicare_recall")
    quotes = importlib.import_module("microcosting_healthworkforce.unit_quotes")
    example = args.provider_root / "examples/unit_quotes"
    release = quotes.UnitQuoteRelease.model_validate_json(
        (example / "sa_medicare_release.json").read_bytes()
    )
    request = recall.SaMedicareRecallRequest.model_validate_json(
        (example / "sa_medicare_request.json").read_bytes()
    )
    selection = recall.price_sa_medicare_recall(release, request)
    assert tuple(row.quantity.quantity for row in selection.base_prices.rows) == (1, 1, 1)
    assert selection.item_factors == (Fraction(13, 10), Fraction(39, 40), Fraction(39, 40))
    assert selection.item_amounts == (Fraction(130), Fraction(78), Fraction(117, 2))
    assert selection.item_terms_total == Fraction(533, 2)
    weights = tuple(
        quotes.QuoteQuantity(
            quantity_id=row.quantity.quantity_id,
            quote_id=row.quote.quote_id,
            unit="item",
            quantity=row.quantity.quantity * factor,
            valued_on=row.quantity.valued_on,
            quantity_kind="analyst_assumption",
            basis="Fictional pricing weight; the original item count remains one",
        )
        for row, factor in zip(selection.base_prices.rows, selection.item_factors, strict=True)
    )
    report = verify_sa_quote_parity(
        args,
        adapter,
        dapane,
        release,
        weights,
        target="fictional-sa-medicare-recall",
        unit="item",
        component_basis="Fictional procedural payment pricing weight",
        digest="a48bc26a8d34dfb07f5f948685d10db5bbc031568f5ca74753d0c25ee0cc776f",
        total=selection.item_terms_total,
        rounded="266.50",
        expected_lines={
            item.item_id: amount
            for item, amount in zip(request.items, selection.item_amounts, strict=True)
        },
    )
    (args.output / "workforce-sa-medicare-recall.json").write_text(
        json.dumps(
            {
                "item_counts": [str(row.quantity.quantity) for row in selection.base_prices.rows],
                "factors": [str(f) for f in selection.item_factors],
                "report": report,
            },
            sort_keys=True,
        ),
        encoding="utf-8",
    )


def verify_sa_consultation(args, adapter, dapane):
    """Compare the existing snapshot calculation with native pricing."""
    quotes = importlib.import_module("microcosting_healthworkforce.unit_quotes")
    example = args.provider_root / "examples/unit_quotes"
    release = quotes.UnitQuoteRelease.model_validate_json(
        (example / "sa_consultation_release.json").read_bytes()
    )
    request = json.loads((example / "sa_consultation_request.json").read_text())
    quantities = tuple(
        quotes.QuoteQuantity.model_validate_json(json.dumps(row)) for row in request["quantities"]
    )
    assert tuple(q.quantity for q in quantities) == (Fraction(3, 8), Fraction(3, 4))
    selection = quotes.price_units(release, quantities)
    assert tuple(row.cost for row in selection.rows) == (Fraction(45), Fraction(1443, 50))
    assert selection.total == Fraction(3693, 50)
    report = verify_sa_quote_parity(
        args,
        adapter,
        dapane,
        release,
        quantities,
        target="fictional-sa-consultation",
        unit="hour",
        component_basis="Fictional consultation pricing allocation",
        digest="718d9daaef9254909d3f71f1eab3504ee2dc8ac398184edb557a7c9bd919e06a",
        total=selection.total,
        rounded="73.86",
        expected_lines={row.quantity.quantity_id: row.cost for row in selection.rows},
    )
    (args.output / "workforce-sa-consultation.json").write_text(
        json.dumps(report, sort_keys=True), encoding="utf-8"
    )


def verify_nsw_tesl_funding(args, dapane):
    """Value a fictional funding allocation without creating an expense."""
    candidates = importlib.import_module("microcosting_healthworkforce.condition_candidates")
    coverage = importlib.import_module("microcosting_healthworkforce.source_coverage_handoff")
    path = (
        args.provider_root / "conductor/reviews/workforce-nsw-tesl-funding-source-candidates.json"
    )
    candidate = candidates.PublishedFundingCandidate.model_validate_json(path.read_bytes())
    sources = coverage.load_coverage_handoff(args.provider_root).portfolio.sources
    candidate.check_sources(sources)
    source = next(item for item in sources.records if item.source_id == candidate.source_id)
    policy = next(item for item in sources.records if item.source_id == candidate.policy_source_id)
    assert source.applicability == "unresolved" and source.published_on == date(2022, 11, 4)
    assert policy.applicability == "unresolved" and policy.published_on == date(2019, 9, 3)
    assert (candidate.allocation_unit, candidate.ceiling_unit) == ("AUD/year", "AUD")
    assert (candidate.annual_allocation_aud, candidate.accumulation_ceiling_aud) == (
        "38000",
        "76000",
    )
    reviewed_on = date(2026, 12, 4)
    for record in (source, policy):
        record.require_published_by(reviewed_on)
        record.require_retrieved_by(reviewed_on)

    request = json.loads((args.dapane_root / "fixtures/activity-funding.json").read_text())
    assert len(request["quotes"]) == len(request["usage"]) == 1, (
        "The funding fixture must contain one quote and one usage"
    )
    request["run_id"] = "fictional-nsw-tesl-funding"
    request["knowledge_cutoff"] = reviewed_on.isoformat()
    request["policy"]["price_year"] = 2022
    quote = request["quotes"][0]
    quote.update(
        target="nsw_tesl_funding",
        unit="fte_year",
        amount=candidate.annual_allocation_aud,
        price_year=2022,
        valid_from=candidate.starts_on.isoformat(),
        valid_to=candidate.ends_on.isoformat(),
        known_from=reviewed_on.isoformat(),
        source={
            "id": source.source_id,
            "version": "2022-23",
            "evidence": "derived",
            "access": "public",
            "validation": "source_verified",
            "content_digest": "sha256:" + candidate.source_sha256,
            "locator": source.uri,
        },
    )
    usage = request["usage"][0]
    usage.update(
        target=quote["target"],
        unit=quote["unit"],
        quantity={"numerator": "3", "denominator": "5"},
        service_date=source.published_on.isoformat(),
    )
    report = dapane.evaluate(request)
    assert report["policy"]["basis"] == "funding"
    assert report["quote_snapshots"][0]["source"]["content_digest"] == (
        "sha256:" + candidate.source_sha256
    )
    assert len(report["lines"]) == 1
    assert exact(report["totals"]["exact"]) == Fraction(22800)
    assert report["totals"]["rounded"] == "22800.00"
    native_parity(request, args.cli, report)
    wrong_basis = copy.deepcopy(request)
    wrong_basis["policy"]["basis"] = "economic_cost"
    rejected(lambda: dapane.evaluate(wrong_basis), "valuation_mismatch")
    before_capture = date(2022, 11, 4)
    for record in (source, policy):
        rejected(lambda: record.require_retrieved_by(before_capture))
    before_review = copy.deepcopy(request)
    before_review["knowledge_cutoff"] = before_capture.isoformat()
    rejected(lambda: dapane.evaluate(before_review), "quote_not_known")
    before_publication = copy.deepcopy(request)
    before_publication["knowledge_cutoff"] = "2022-11-03"
    rejected(lambda: dapane.evaluate(before_publication), "quote_not_known")
    (args.output / "workforce-nsw-tesl-funding.json").write_text(
        json.dumps(report, sort_keys=True), encoding="utf-8"
    )


def verify_workforce_subcaps(args):
    """Check the installed provider's expense caps independently of Dapane."""
    reimbursement = importlib.import_module("microcosting_healthworkforce.reimbursement")
    path = args.dapane_root / "fixtures/workforce/nsw-tesl-subcaps.json"
    payload = json.loads(path.read_text(encoding="utf-8"))
    period = reimbursement.ReimbursementPeriod.model_validate_json(json.dumps(payload))
    ledger = reimbursement.build_reimbursement_ledger(period)
    assert [row.cost for row in ledger.rows] == [Fraction(1000), Fraction(2000), Fraction(1000)]
    assert ledger.total == Fraction(4000)
    assert [(item.subcap_id, item.remaining) for item in ledger.subcaps_remaining] == [
        ("device", Fraction(0))
    ]
    invalid = copy.deepcopy(payload)
    invalid["subcaps"][0]["claim_ids"] = ["missing"]
    rejected(lambda: reimbursement.ReimbursementPeriod.model_validate_json(json.dumps(invalid)))
    (args.output / "workforce-nsw-tesl-subcaps.json").write_text(
        json.dumps(
            {
                "claim_costs": [str(row.cost) for row in ledger.rows],
                "total": str(ledger.total),
                "subcaps_remaining": {
                    item.subcap_id: str(item.remaining) for item in ledger.subcaps_remaining
                },
            },
            sort_keys=True,
        ),
        encoding="utf-8",
    )


def verify_workforce_wage_boundary(args):
    """Check the provider's published dates without inferring eligibility."""
    candidates = importlib.import_module("microcosting_healthworkforce.condition_candidates")
    source = args.provider_root / "conductor/reviews/workforce-national-award-source-rates.json"
    batch = candidates.PublishedWageCandidates.model_validate_json(source.read_bytes())
    for candidate_id in (
        "ma000027-dental-assistant-level3-20260701",
        "ma000027-pathology-collector-level5-20260701",
    ):
        wage = next(row for row in batch.records if row.candidate_id == candidate_id)
        assert wage.last_published_day == date(2026, 12, 31)
        kwargs = {"component": "salary", "known_from": date(2026, 12, 1)}
        quote = candidates.published_wage_quote(
            wage, "hour", period=(date(2026, 12, 31), date(2027, 1, 1)), **kwargs
        )
        assert quote.status == "candidate"
        assert str(quote.amount) == wage.amounts_aud["hour"]
        try:
            candidates.published_wage_quote(
                wage, "hour", period=(date(2027, 1, 1), date(2027, 2, 1)), **kwargs
            )
        except ValueError as error:
            assert "last published day" in str(error)
        else:
            raise AssertionError("Workforce accepted a quote beyond the published table")

    source = args.provider_root / "conductor/reviews/workforce-held-public-wage-source-rates.json"
    batch = candidates.PublishedWageCandidates.model_validate_json(source.read_bytes())
    wage = next(
        row
        for row in batch.records
        if row.candidate_id == "nt-schedule-11-ao3-salary-row-1-2025-11-17"
    )
    assert wage.date_basis == "calendar" and wage.trigger_on == date(2025, 11, 17)
    kwargs = {"component": "salary", "known_from": date(2025, 11, 18)}
    quote = candidates.published_wage_quote(
        wage, "year", period=(date(2025, 11, 17), date(2025, 11, 18)), **kwargs
    )
    assert quote.status == "candidate" and str(quote.amount) == wage.amounts_aud["year"]
    for period in (
        (date(2025, 11, 16), date(2025, 11, 17)),
        (date(2025, 11, 16), date(2025, 11, 18)),
    ):
        try:
            candidates.published_wage_quote(wage, "year", period=period, **kwargs)
        except ValueError as error:
            assert "published calendar trigger" in str(error)
        else:
            raise AssertionError("Workforce accepted a quote before the published date")


def verify_workforce_recall_history(args):
    """Check the installed provider's cross-batch identity guard."""
    recall = importlib.import_module("microcosting_healthworkforce.recall_exclusions")
    start = datetime(2026, 1, 1, 10, tzinfo=UTC)

    def episode(identity, at):
        segment = recall.RecallSegment(identity + ":work", "work", at, at + timedelta(minutes=5))
        return recall.RecallEpisode(identity, "synthetic-worker", at, (segment,))

    events = (episode("first", start), episode("later", start + timedelta(hours=2)))
    history = recall.RecallHistory("synthetic-worker", start, None, complete=True)
    method, window = "previous_commencement_half_open_v1", timedelta(hours=1)
    whole = recall.partition_repeat_recalls(events, window, history, method)
    first = recall.partition_repeat_recalls(events[:1], window, history, method)
    later = recall.partition_repeat_recalls(events[1:], window, first.next_history, method)
    assert whole.recalls == first.recalls + later.recalls
    assert whole.next_history == later.next_history
    for duplicate in (
        replace(events[1], event_id=events[0].event_id),
        replace(
            events[1],
            segments=(replace(events[1].segments[0], segment_id=events[0].segments[0].segment_id),),
        ),
    ):
        try:
            recall.partition_repeat_recalls((duplicate,), window, first.next_history, method)
        except ValueError as error:
            assert "unique" in str(error)
        else:
            raise AssertionError("Workforce accepted a reused recall identity")
    (args.output / "workforce-recall-history.json").write_text(
        json.dumps({"whole_and_split_equal": True, "duplicate_ids_rejected": True}),
        encoding="utf-8",
    )


def workforce(args, dapane):
    """Export a real provider release and price explicit synthetic staff exposure."""
    assert sys.version_info[:3] == (3, 15, 2), sys.version
    installed(
        "microcosting_healthworkforce",
        "microcosting-healthworkforce",
        args.provider_root,
    )
    adapter = importlib.import_module("microcosting_healthworkforce.dapane_adapter")
    quotes = importlib.import_module("microcosting_healthworkforce.unit_quotes")
    legacy = importlib.import_module("src.unit_quotes")
    assert quotes is legacy
    assert quotes.UnitQuoteRelease is legacy.UnitQuoteRelease

    example = args.provider_root / "examples/dapane"
    release = quotes.UnitQuoteRelease.model_validate_json(
        (example / "qld-hp3p1-release.json").read_text()
    )
    binding_data = json.loads((example / "qld-hp3p1-bindings.json").read_text())
    if isinstance(binding_data, dict):
        binding_data = binding_data["bindings"]
    bindings = tuple(
        adapter.DapaneQuoteBinding(**{**row, "components": tuple(row["components"])})
        for row in binding_data
    )
    artifact = adapter.export_dapane_quotes(release, bindings)
    encoded = json.dumps(artifact, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    digest = artifact["artifact_sha256"]
    pins = json.loads((args.dapane_root / "docs/provider-consumers.lock.json").read_text())
    assert digest == pins["workforce"]["artifact_sha256"]
    loaded = adapter.load_dapane_quotes_json(encoded, expected_sha256=digest)
    assert loaded == artifact
    hour = next(quote for quote in artifact["quotes"] if quote["unit"] == "hour")
    minute = next(quote for quote in artifact["quotes"] if quote["unit"] == "minute")
    assert hour["amount"] == minute["amount"] == "46.0658"
    assert hour["per_quantity"] == "1"
    assert minute["per_quantity"] == "60"
    assert hour["components"] == minute["components"] == ["base_salary"]
    assert minute["source"]["content_digest"] == (
        "sha256:6948663378e34af05b8dbf91d8799ad1dc14ee831136dc57165d3241d1af17ff"
    )

    quantity = quotes.QuoteQuantity(
        quantity_id="qualification-20min",
        quote_id=hour["id"],
        unit="hour",
        quantity=Fraction(1, 3),
        valued_on=date(2026, 11, 15),
        quantity_kind="analyst_assumption",
        basis="Synthetic twenty-minute exposure for installed-adapter qualification",
    )
    options = {
        "expected_sha256": digest,
        "run_id": "installed-workforce-qualification",
        "knowledge_cutoff": date(2026, 11, 15),
    }
    quantity_before = quantity.model_dump()
    request = adapter.build_dapane_request(encoded, (quantity,), **options)
    before = copy.deepcopy(request)
    report = dapane.evaluate(request)
    assert request == before
    assert report == adapter.evaluate_dapane(encoded, (quantity,), **options)
    assert quantity.model_dump() == quantity_before
    assert exact(report["totals"]["exact"]) == Fraction(230329, 15000)
    assert report["totals"]["rounded"] == "15.36"
    native_parity(request, args.cli, report)

    original_binding = next(binding for binding in bindings if binding.quote_id == hour["id"])
    old_quantity = quotes.QuoteQuantity(
        quantity_id=quantity.quantity_id,
        quote_id=original_binding.provider_quote_id,
        unit="hour",
        quantity=Fraction(1, 3),
        valued_on=quantity.valued_on,
        quantity_kind=quantity.quantity_kind,
        basis=quantity.basis,
    )
    assert legacy.price_units(release, (old_quantity,)).total == Fraction(230329, 15000)
    duplicate = copy.deepcopy(request)
    line = copy.deepcopy(duplicate["usage"][0])
    line["id"] += "-duplicate"
    duplicate["usage"].append(line)
    rejected(lambda: dapane.evaluate(duplicate), "component_overlap")
    altered = copy.deepcopy(artifact)
    altered["quotes"][0]["amount"] = "999"
    rejected(lambda: adapter.load_dapane_quotes_json(json.dumps(altered), expected_sha256=digest))
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "workforce-release.json").write_text(encoded, encoding="utf-8")
    (args.output / "handoff.json").write_text(
        json.dumps({"sha256": digest, "quote_id": minute["id"]}),
        encoding="utf-8",
    )
    verify_dated_workforce(args, adapter)
    verify_sa_recall_vehicle(args, adapter, dapane)
    verify_sa_medicare_recall(args, adapter, dapane)
    verify_sa_consultation(args, adapter, dapane)
    verify_nsw_tesl_funding(args, dapane)
    verify_workforce_subcaps(args)
    verify_workforce_wage_boundary(args)
    verify_workforce_recall_history(args)
    return [
        "installed-workforce-and-legacy-identity",
        "source-selected-dated-release",
        "exact-nonterminating-exposure-and-native-parity",
        "legacy-pricing-parity",
        "duplicate-components-and-tampered-artifact-rejected",
        "exact-hour-minute-transport",
        "dated-workforce-award-overtime-and-legacy-parity",
        "sa-recall-vehicle-distance-selection-and-native-parity",
        "sa-medicare-procedural-weights-and-native-parity",
        "sa-consultation-snapshot-and-native-parity",
        "nsw-tesl-funding-view-and-native-parity",
        "workforce-only-reviewed-reimbursement-subcaps",
        "workforce-only-published-wage-boundary",
        "workforce-only-calendar-wage-start",
        "workforce-only-recall-history-identities",
    ]


def verify_gdna_qc(args, dapane, workbook, history, legacy_engine):
    """Compare the original QC labour rows with exact native and legacy results."""
    inspection = history.inspect_gdna_qc_workbook(workbook)
    request = history.historical_gdna_qc_request(workbook)
    report = dapane.evaluate(request)
    native_parity(request, args.cli, report)
    assert report["status"] == "complete"
    assert inspection["repairs_applied"] == []
    labour_sheet = "Labour - Usage - VCGS"
    consumables_sheet = "Cons -  Costs and Util - VCGS"
    sheets = inspection["sheets"]
    cases = {
        f"G{row}": (labour_sheet, f"AB{row}", Fraction("2.16"), f"L{row}", 60) for row in (32, 33)
    }
    cases.update(
        {
            f"F{row}": (
                consumables_sheet,
                f"J{row}",
                Fraction(sheets[consumables_sheet][f"F{row}"]["cached"]),
                f"E{row}",
                1,
            )
            for row in range(13, 20)
        }
    )
    assert len(report["lines"]) == len(cases)
    assert {line["id"] for line in report["lines"]} == cases.keys()

    expected_total = Fraction()
    rounded_total = Fraction()
    comparisons = {}
    for line in report["lines"]:
        sheet, output_cell, quantity, price_cell, denominator = cases[line["id"]]
        cells = sheets[sheet]
        expected = quantity * Fraction(cells[price_cell]["cached"]) / denominator
        cache = Fraction(cells[output_cell]["cached"])
        legacy = legacy_engine.get_cell_value(sheet, output_cell)
        assert legacy is not None
        assert exact(line["quantity"]) == quantity
        assert exact(line["exact"]) == expected
        assert Fraction(line["rounded"]) == round(expected, 2)
        # The original caches and historical reader represent binary spreadsheet
        # values. This tolerance is only for comparisons with those values.
        assert abs(cache - expected) <= Fraction(1, 10**12)
        assert abs(Fraction(str(legacy)) - cache) <= Fraction(1, 10**12)
        expected_total += expected
        rounded_total += round(expected, 2)
        comparisons[output_cell] = {
            "legacy": str(legacy),
            "cache_minus_exact": str(cache - expected),
        }

    assert exact(report["totals"]["exact"]) == expected_total
    assert Fraction(report["totals"]["rounded"]) == rounded_total
    (args.output / "gdna-qc-request.json").write_text(
        json.dumps(request, allow_nan=False, indent=2) + "\n", encoding="utf-8"
    )
    (args.output / "gdna-qc-replay.json").write_text(
        json.dumps(
            {"workbook": inspection, "report": report, "comparisons": comparisons},
            allow_nan=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


def verify_genomics_cost_stages(args, dapane, workbook, legacy):
    """Verify booked stage costs and hourly components against the original cells."""
    stages = installed(
        "genomics_microcosting.dapane_stage_replay", "genomics-microcosting", args.provider_root
    )
    # Independent row map from the workbook's Summary and Detailed Table sheets.
    cases = {
        "Panel": (8, 22, 109, 78, 51),
        "EA-P": (23, 280, 373, 342, 51),
        "EA-T": (38, 544, 649, 611, 58),
        "WGA-P": (53, 844, 938, 907, 46),
        "WGA-T": (68, 1090, 1187, 1155, 46),
    }
    output = args.output / "genomics-stage-replays"
    output.mkdir(exist_ok=True)
    tolerance = Fraction(1, 10**12)
    comparisons = {}

    def cell(sheet, coordinate):
        return Fraction(str(legacy.get_cell_value(sheet, coordinate)))

    def evaluate(request):
        report = dapane.evaluate(request)
        native_parity(request, args.cli, report)
        run_id = report["run_id"]
        assert report["status"] == "complete", run_id
        exact_total = Fraction()
        rounded_total = Fraction()
        for line in report["lines"]:
            value = exact(line["exact"])
            rounded = round(value, 2)
            assert Fraction(line["rounded"]) == rounded, (run_id, line["id"])
            exact_total += value
            rounded_total += rounded
        assert exact(report["totals"]["exact"]) == exact_total, run_id
        assert Fraction(report["totals"]["rounded"]) == rounded_total, run_id
        (output / f"{run_id}.request.json").write_text(
            json.dumps(request, indent=2, allow_nan=False) + "\n", encoding="utf-8"
        )
        (output / f"{run_id}.report.json").write_text(
            json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8"
        )
        return report

    def compare(report, expected):
        actual = exact(report["totals"]["exact"])
        assert abs(actual - expected) <= tolerance, report["run_id"]
        comparisons[report["run_id"]] = {
            "actual": str(actual),
            "workbook_expected": str(expected),
            "residual": str(actual - expected),
            "line_rounded": report["totals"]["rounded"],
        }

    for scenario, (row, labour, consumables, equipment, count) in cases.items():
        library = evaluate(stages.historical_library_preparation_request(workbook, scenario))
        assert len(library["lines"]) == count
        grouped = {
            component: sum(
                exact(line["exact"])
                for line in library["lines"]
                if line["components"] == [component]
            )
            for component in ("equipment", "consumables", "loaded_labour", "overhead")
        }
        for component, column in zip(grouped, ("B", "E", "H", "K"), strict=True):
            assert abs(grouped[component] - cell("Summary Table", f"{column}{row}")) <= tolerance
        equipment_lines = {
            line["id"]: exact(line["exact"])
            for line in library["lines"]
            if line["components"] == ["equipment"]
        }
        start = 21 if scenario == "WGA-T" else 13
        runs = 3 if scenario in ("EA-T", "WGA-T") else 1
        booked_equipment = {
            f"equipment-U{source_row}": runs * cell("Eq - Usage - VCGS", f"U{source_row}")
            for source_row in range(start, start + 5)
        }
        assert equipment_lines.keys() == booked_equipment.keys(), scenario
        for use, booked in booked_equipment.items():
            assert abs(equipment_lines[use] - booked) <= tolerance, (scenario, use)
        for line in library["lines"]:
            if line["id"].startswith(("labour-", "consumable-")):
                reference = line["id"].split("-", 1)[1]
                assert abs(exact(line["exact"]) - cell("Detailed Table", reference)) <= tolerance
        direct = grouped["equipment"] + grouped["consumables"] + grouped["loaded_labour"]
        assert grouped["overhead"] == direct * Fraction("0.27")
        compare(library, cell("Summary Table", f"N{row}"))

        qc = evaluate(stages.historical_qc_full_request(workbook, scenario))
        expected_lines = {
            "G32": labour,
            "G33": labour + 1,
            "equipment-U7": equipment,
            **{f"F{13 + step}": consumables + step for step in range(7)},
        }
        actual_lines = {line["id"]: exact(line["exact"]) for line in qc["lines"]}
        assert actual_lines.keys() == {*expected_lines, "stage-overhead"}
        workbook_direct = Fraction()
        for use, detail_row in expected_lines.items():
            expected = cell("Detailed Table", f"N{detail_row}")
            assert abs(actual_lines[use] - expected) <= tolerance
            workbook_direct += expected
        assert actual_lines["stage-overhead"] == Fraction("0.27") * sum(
            actual_lines[use] for use in expected_lines
        )
        compare(qc, workbook_direct * Fraction("1.27"))

    labour_sheet = "Labour - Costs - VCGS"
    for band, row, salary_column, coordinate in (
        ("technician-midpoint", 3, "W", "AC3"),
        ("scientist-midpoint", 4, "W", "AC4"),
        ("scientist-lower", 4, "V", "AB4"),
    ):
        report = evaluate(stages.historical_loaded_labour_request(workbook, band))
        inputs = {
            column: cell(labour_sheet, f"{column}{row}")
            for column in ("J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", salary_column)
        }
        hours = 52 * inputs["K"] * inputs["L"]
        base = inputs[salary_column] / hours
        leave = inputs["S"] / 52
        # Independently expand the saved salary formula using the legacy reader.
        expected = {
            "base_salary": base,
            "superannuation": base * inputs["J"],
            "average_penalties": base * inputs["M"],
            "public_holiday_penalty": base * inputs["N"],
            "private_practice_loading": base * inputs["O"],
            "attraction_retention_allowance": base * inputs["P"],
            "sick_leave": base * inputs["Q"],
            "professional_development": inputs["R"] / hours,
            "repeated_base_in_leave_formula": base,
            "annual_leave_weeks": base * leave,
            "annual_leave_loading": base * (1 + leave) * inputs["T"],
        }
        lines = report["lines"]
        assert len(lines) == len(expected), band
        assert {line["id"] for line in lines} == expected.keys(), band
        for line in lines:
            component = line["id"]
            assert line["components"] == [component], (band, component)
            assert abs(exact(line["exact"]) - expected[component]) <= tolerance, (band, component)
        compare(report, cell(labour_sheet, coordinate))

    (output / "workbook-comparison.json").write_text(
        json.dumps(comparisons, indent=2) + "\n", encoding="utf-8"
    )


def genomics(args, dapane):
    """Consume the workforce file in the independently pinned genomic environment."""
    assert sys.version_info[:3] == (3, 15, 2), sys.version
    installed("genomics_microcosting", "genomics-microcosting", args.provider_root)
    assert importlib.util.find_spec("microcosting_healthworkforce") is None
    adapter = importlib.import_module("genomics_microcosting.dapane_adapter")
    encoded = (args.output / "workforce-release.json").read_text(encoding="utf-8")
    handoff = json.loads((args.output / "handoff.json").read_text())
    options = {
        "release_digest": handoff["sha256"],
        "quote_id": handoff["quote_id"],
        "service_date": "2026-11-15",
        "knowledge_cutoff": "2026-11-15",
        "role_mapping_basis": (
            "Qualification scenario maps historical extraction tasks to QLD HP3.1 "
            "base pay; this does not assert classification or payroll equivalence."
        ),
    }
    expected_shares = [
        ["26.87"],
        ["13.44", "13.43"],
        ["8.96", "8.96", "8.95"],
        ["6.72", "6.72", "6.72", "6.71"],
        ["5.38", "5.38", "5.37", "5.37", "5.37"],
        ["4.48", "4.48", "4.48", "4.48", "4.48", "4.47"],
    ]
    full_report = None
    for count, expected in enumerate(expected_shares, 1):
        specimens = tuple(f"specimen-{index:02}" for index in range(count))
        batches = (adapter.ExtractionBatch(f"batch-{count}", specimens),)
        case = {**options, "run_id": f"installed-genomics-{count}", "batches": batches}
        batches_before = copy.deepcopy(batches)
        request = adapter.manual_dna_extraction_request(encoded, **case)
        before = copy.deepcopy(request)
        report = dapane.evaluate(request)
        assert request == before
        assert report == adapter.evaluate_manual_dna_extraction(encoded, **case)
        assert batches == batches_before
        assert exact(report["totals"]["exact"]) == Fraction(1612303, 60000)
        assert report["totals"]["rounded"] == "26.87"
        assert len(report["lines"]) == 2
        assert len(report["allocations"]) == 1
        assert [item["rounded"] for item in report["allocations"][0]["shares"]] == expected
        assert report["totals"]["unattributed"] == "0.00"
        native_parity(request, args.cli, report)
        full_report = report

    specimens = ("specimen-00", "specimen-01", "specimen-02")
    attempts = (
        adapter.ExtractionBatch("attempt-1", specimens, outcome="failed"),
        adapter.ExtractionBatch("attempt-2", specimens, outcome="completed", repeat_of="attempt-1"),
    )
    case = {**options, "run_id": "installed-failed-retry", "batches": attempts}
    request = adapter.manual_dna_extraction_request(encoded, **case)
    report = adapter.evaluate_manual_dna_extraction(encoded, **case)
    assert exact(report["totals"]["exact"]) == Fraction(1612303, 30000)
    assert report["totals"]["rounded"] == "53.74"
    assert len(report["lines"]) == 4
    assert len(report["allocations"]) == 2
    totals = [item["total"] for item in report["object_totals"] if item["object_id"] in specimens]
    assert totals == ["17.92", "17.92", "17.90"]
    native_parity(request, args.cli, report)
    duplicate = copy.deepcopy(request)
    line = copy.deepcopy(duplicate["usage"][0])
    line["id"] += "-duplicate"
    duplicate["usage"].append(line)
    rejected(lambda: dapane.evaluate(duplicate), "component_overlap")
    for overrides in (
        {"knowledge_cutoff": "2026-11-14"},
        {"service_date": "2026-11-16"},
        {"role_mapping_basis": ""},
        {"release_digest": "0" * 64},
    ):
        invalid = {**case, **overrides}
        rejected(lambda invalid=invalid: adapter.evaluate_manual_dna_extraction(encoded, **invalid))

    # Isolate ledger-granularity changes from the separate source/rate change.
    # These are synthetic normalized per-specimen rows under the CURRENT quote,
    # not a relabelled historical price or an additional real resource ledger.
    control = {
        "schema_version": "0.1",
        "run_id": "same-rate-per-specimen-rounding-control",
        "knowledge_cutoff": options["knowledge_cutoff"],
        "policy": copy.deepcopy(full_report["policy"]),
        "quotes": copy.deepcopy(full_report["quote_snapshots"]),
        "usage": [],
        "objects": [],
    }
    selected_quote = control["quotes"][0]
    for index in range(6):
        specimen = f"control-specimen-{index}"
        control["objects"].append({"id": specimen, "kind": "specimen"})
        for step, quantity in (
            ("labwork", "5"),
            ("admin", {"numerator": "5", "denominator": "6"}),
        ):
            identity = f"{specimen}-{step}"
            control["usage"].append(
                {
                    "id": identity,
                    "use_id": identity,
                    "kind": "resource_use",
                    "target": selected_quote["target"],
                    "unit": "minute",
                    "quantity": quantity,
                    "service_date": options["service_date"],
                    "quote_id": selected_quote["id"],
                    "source": {
                        "id": "synthetic-rounding-control",
                        "version": "1",
                        "evidence": "synthetic",
                        "access": "public",
                        "validation": "unvalidated",
                        "locator": "Independent nominal-six-specimen ledger comparison",
                    },
                    "object_ids": [specimen],
                    "attribution_object_id": specimen,
                }
            )
    control_report = dapane.evaluate(control)
    assert exact(control_report["totals"]["exact"]) == Fraction(1612303, 60000)
    assert control_report["totals"]["rounded"] == "26.88"
    assert full_report["totals"]["rounded"] == "26.87"
    assert {item["total"] for item in control_report["object_totals"]} == {"4.48"}
    native_parity(control, args.cli, control_report)

    checks = [
        "installed-genomics-without-workforce-import",
        "six-batch-occupancies-and-native-parity",
        "failed-attempt-and-retry-per-batch-allocation",
        "source-ledger-and-allocated-views-not-double-counted",
        "same-rate-rounding-granularity-difference-separated-from-source-change",
        "source-dates-digest-and-role-mapping-rejections",
    ]
    if args.stage == "genomics-handoff":
        return checks

    workbook = args.historical_workbook or args.provider_root / (
        "data/Microcosting - Study 1 - Utilisation and Microcosts v15 (20230902).xlsm"
    )
    history = importlib.import_module("genomics_microcosting.dapane_workbook")
    observations = history.inspect_manual_extraction_workbook(workbook)
    historical_request = history.historical_manual_extraction_request(workbook)
    historical_report = dapane.evaluate(historical_request)
    native_parity(historical_request, args.cli, historical_report)
    comparison = history.compare_manual_extraction_workbook(workbook, full_report)
    sheet_module = importlib.import_module("genomics_microcosting.sheet_manager")
    engine_module = importlib.import_module("genomics_microcosting.calculation_engine")
    manager = sheet_module.SheetManager(workbook)
    legacy_engine = engine_module.CalculationEngine(manager)
    legacy_values = adapter.historical_manual_extraction(legacy_engine)
    for cell in ("AB22", "AB23", "AB24"):
        assert legacy_values[cell] is not None
        assert abs(
            Fraction(str(legacy_values[cell])) - Fraction(observations["cells"][cell]["cached"])
        ) <= Fraction(1, 10**12)
    assert observations["workbook_sha256"] == (
        "2990ff57504a51c5a9152b053a8e7cfa0e490f27a75bb356810f3564f96b5eb4"
    )
    assert observations["repairs_applied"] == []
    cells = observations["cells"]
    assert Fraction(cells["D22"]["cached"]) == 30
    assert Fraction(cells["D23"]["cached"]) == 5
    assert Fraction(cells["E22"]["cached"]) == Fraction(cells["E23"]["cached"]) == 6
    lab_rate = Fraction(cells["L22"]["cached"])
    admin_rate = Fraction(cells["L23"]["cached"])
    expected_lab = Fraction(5, 60) * lab_rate
    expected_admin = Fraction(5, 6 * 60) * admin_rate
    assert exact(historical_report["totals"]["exact"]) == expected_lab + expected_admin
    # Original spreadsheet caches use binary arithmetic. Compare that historical
    # representation independently; it is not the exact engine's rounding policy.
    assert abs(Fraction(cells["AB22"]["cached"]) - expected_lab) <= Fraction(1, 10**12)
    assert abs(Fraction(cells["AB23"]["cached"]) - expected_admin) <= Fraction(1, 10**12)
    assert comparison["mechanical_extraction"] == observations
    assert comparison["historical_replay"] == historical_report
    assert comparison["current_revaluation"] == full_report
    assert comparison["classification"]["formula_repairs_applied"] == []
    assert comparison["classification"]["changed_rate_or_components"] is True
    assert comparison["classification"]["scientific_validation"] is False
    # Provider-owned assertions qualify the precise mechanical/replay distinction;
    # retain the full result only as an ephemeral receipt, never a public artifact.
    (args.output / "historical-comparison.json").write_text(
        json.dumps(comparison, ensure_ascii=False, default=str), encoding="utf-8"
    )
    verify_gdna_qc(args, dapane, workbook, history, legacy_engine)
    verify_genomics_cost_stages(args, dapane, workbook, legacy_engine)
    return [
        *checks,
        "historical-workbook-inspection-and-native-replay",
        "installed-legacy-calculator-entry-point-and-cache-parity",
        "tapestation-gdna-quality-control-exact-json-and-workbook-parity",
        "booked-equipment-overhead-loaded-labour-and-five-library-preparation-pathways",
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("workforce", "genomics", "genomics-handoff"))
    parser.add_argument("--provider-root", type=Path, required=True)
    parser.add_argument("--dapane-root", type=Path, required=True)
    parser.add_argument("--cli", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--historical-workbook", type=Path)
    args = parser.parse_args()
    if args.historical_workbook is not None and args.stage != "genomics":
        parser.error("--historical-workbook requires the genomics stage")
    assert not Path.cwd().resolve().is_relative_to(args.dapane_root.resolve())
    assert not Path.cwd().resolve().is_relative_to(args.provider_root.resolve())
    dapane = native_boundary(args)
    checks = workforce(args, dapane) if args.stage == "workforce" else genomics(args, dapane)
    print(
        json.dumps(
            {
                "status": "passed",
                "stage": args.stage,
                "python": sys.version.split()[0],
                "engine_version": dapane.__version__,
                "checks": ["native-extension-and-subcent-parity", *checks],
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
