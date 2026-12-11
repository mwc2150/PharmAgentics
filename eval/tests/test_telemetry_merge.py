"""An export from one laptop's MLflow store keeps the scores it could not see (telemetry_export.merge)."""
from __future__ import annotations

from eval.harness.telemetry_export import merge


def run(system: str, lane: str, run_id: str, started: str, **extra) -> dict:
    return {"system": system, "lane": lane, "run_id": run_id, "started": started, **extra}


OLD = {
    "exported": "2026-12-11T01:20+00:00",
    "latest": [run("briefing_agent", "briefing", "b2", "2026-12-10T10:00+00:00"),
               run("forecast_scripted", "forecast", "f0", "2026-11-05T10:00+00:00")],
    "runs": [run("briefing_agent", "briefing", "b2", "2026-12-10T10:00+00:00"),
             run("briefing_agent@heldout", "briefing", "h1", "2026-12-11T00:00+00:00", split="holdout")],
    "holdout": [run("briefing_agent@heldout", "briefing", "h1", "2026-12-11T00:00+00:00", split="holdout")],
    "cases": {"generated": "2026-12-11T01:20+00:00", "systems": [run("briefing_agent", "briefing", "b2", "2026-12-10T10:00+00:00")]},
    "planted": [{"system": "briefing_agent@planted"}],
}
NEW = {  # a Forecast laptop: an old Briefing run, new Forecast runs, no held-out or planted block
    "exported": "2026-12-11T20:31+00:00",
    "latest": [run("briefing_agent", "briefing", "b1", "2026-12-01T10:00+00:00"),
               run("forecast_rules", "forecast", "r1", "2026-12-11T19:00+00:00")],
    "runs": [run("briefing_agent", "briefing", "b1", "2026-12-01T10:00+00:00"),
             run("forecast_rules", "forecast", "r1", "2026-12-11T19:00+00:00")],
    "cases": {"generated": "2026-12-11T20:31+00:00", "systems": [run("briefing_agent", "briefing", "b1", "2026-12-01T10:00+00:00"),
                                                                  run("forecast_rules", "forecast", "r1", "2026-12-11T19:00+00:00")]},
}


def test_a_newer_run_elsewhere_is_not_replaced_by_an_older_local_one():
    out = merge(OLD, NEW)
    latest = {(r["system"], r["lane"]): r["run_id"] for r in out["latest"]}
    assert latest[("briefing_agent", "briefing")] == "b2"  # the other laptop's newer run stays
    assert latest[("forecast_rules", "forecast")] == "r1"  # the new system is added
    assert latest[("forecast_scripted", "forecast")] == "f0"  # a system this store never ran is kept
    cases = {(c["system"], c["lane"]): c["run_id"] for c in out["cases"]["systems"]}
    assert cases == {("briefing_agent", "briefing"): "b2", ("forecast_rules", "forecast"): "r1"}


def test_held_out_planted_and_every_run_are_kept():
    out = merge(OLD, NEW)
    assert [r["run_id"] for r in out["holdout"]] == ["h1"]
    assert out["planted"] == OLD["planted"]
    assert {r["run_id"] for r in out["runs"]} == {"b2", "h1", "r1"}  # b1 ran before the last export: stale, not added
    assert out["exported"] == NEW["exported"]


def test_merging_twice_changes_nothing():
    once = merge(OLD, NEW)
    assert merge(once, NEW) == once


def test_a_partial_run_never_replaces_a_full_one():
    old = {"exported": "2026-12-11T01:00+00:00", "latest": [run("briefing_scripted", "briefing", "full", "2026-12-10T10:00+00:00", cases=30)]}
    new = {"exported": "2026-12-11T20:00+00:00", "latest": [run("briefing_scripted", "briefing", "five", "2026-12-11T19:00+00:00", cases=5)]}
    assert [r["run_id"] for r in merge(old, new)["latest"]] == ["full"]
    newer_full = {**new, "latest": [run("briefing_scripted", "briefing", "full2", "2026-12-11T19:00+00:00", cases=30)]}
    assert [r["run_id"] for r in merge(old, newer_full)["latest"]] == ["full2"]


def test_a_stale_run_from_one_store_is_not_added():
    old = {"exported": "2026-12-11T01:00+00:00", "latest": []}
    new = {"exported": "2026-12-11T20:00+00:00", "latest": [run("forecast_agent", "forecast", "qwen", "2026-11-20T10:00+00:00"),
                                                              run("forecast_rules", "forecast", "today", "2026-12-11T19:00+00:00")]}
    assert [r["run_id"] for r in merge(old, new)["latest"]] == ["today"]
