"""The Commercial Analyst can delete Forecast questions and reports they no longer need.

A report can go while it is a draft, returned or rejected; one with the reviewers or approved stays, since a
reviewer is waiting on it or leadership reads it. A question can go unless a report holds it (delete the report
first) or it is still running. Deleting is recorded as a usage event. Scripted engine; no model.
"""
from __future__ import annotations

import json
import time

import pytest
from fastapi.testclient import TestClient

from pharmagentics.api import store
from pharmagentics.api.app import app

CLIENT = TestClient(app)
QUESTION = "Mar to Oct 2026: Should any forecast assumptions be reviewed?"


@pytest.fixture(autouse=True)
def _dev_auth(monkeypatch, tmp_path):
    monkeypatch.setenv("PHARMAGENTICS_AUTH", "dev")
    monkeypatch.setenv("PHARMAGENTICS_STATE_DIR", str(tmp_path))
    monkeypatch.delenv("PHARMAGENTICS_STATE_BUCKET", raising=False)
    monkeypatch.delenv("K_SERVICE", raising=False)
    monkeypatch.setenv("FEAGENT_WRITER", "off")
    monkeypatch.setenv("FORECAST_AGENT_MODEL", "rules")
    CLIENT.cookies.clear()


def sign_in(user: str) -> None:
    CLIENT.cookies.clear()
    assert CLIENT.post("/auth/dev-login", data={"username": user}, follow_redirects=False).status_code == 303


def _question(question: str = QUESTION) -> str:
    sign_in("dev-forecast-analyst")
    run_id = CLIENT.post("/api/forecast/ask", json={"question": question}).json()["forecast_run_id"]
    for _ in range(100):
        if CLIENT.get(f"/api/forecast/runs/{run_id}").json()["job_status"] != "running":
            return run_id
        time.sleep(0.1)
    raise AssertionError("the investigation did not finish")


def _report(run_id: str) -> str:
    rid = CLIENT.post("/api/forecast/reports", json={"run_id": run_id}).json()["id"]
    for _ in range(100):
        if CLIENT.get(f"/api/forecast/reports/{rid}").json()["job"]["status"] != "drafting":
            return rid
        time.sleep(0.1)
    raise AssertionError("the draft did not finish")


def _ids(path: str, key: str, field: str) -> set[str]:
    return {x[field] for x in CLIENT.get(path).json()[key]}


def test_the_analyst_deletes_a_question():
    run_id = _question()
    assert run_id in _ids("/api/forecast/runs", "runs", "forecast_run_id")
    res = CLIENT.delete(f"/api/forecast/runs/{run_id}")
    assert res.status_code == 200, res.text
    assert run_id not in _ids("/api/forecast/runs", "runs", "forecast_run_id")
    assert CLIENT.get(f"/api/forecast/runs/{run_id}").status_code == 404
    events = [json.loads(store.backend().read(k)) for k in store.backend().keys("events/")]
    assert any(e["kind"] == "forecast_run_deleted" and e.get("forecast_run_id") == run_id for e in events)


def test_a_question_in_a_report_goes_only_after_its_report():
    run_id = _question()
    rid = _report(run_id)
    res = CLIENT.delete(f"/api/forecast/runs/{run_id}")
    assert res.status_code == 409 and "Delete the report first" in res.json()["detail"]
    assert CLIENT.delete(f"/api/forecast/reports/{rid}").status_code == 200
    assert rid not in _ids("/api/forecast/reports", "reports", "id")
    assert CLIENT.delete(f"/api/forecast/runs/{run_id}").status_code == 200


def test_a_report_with_the_reviewers_or_approved_stays():
    run_id = _question()
    rid = _report(run_id)
    assert CLIENT.post(f"/api/forecast/reports/{rid}/submit", json={"recipients": ["BM"]}).status_code == 200
    assert CLIENT.delete(f"/api/forecast/reports/{rid}").status_code == 409  # pending review
    sign_in("dev-forecast-manager")
    assert CLIENT.post(f"/api/forecast/reports/{rid}/review", json={"decision": "approved"}).status_code == 200
    sign_in("dev-forecast-analyst")
    assert CLIENT.delete(f"/api/forecast/reports/{rid}").status_code == 409  # approved: leadership reads it
    assert CLIENT.delete(f"/api/forecast/runs/{run_id}").status_code == 409  # its question stays with it


def test_a_rejected_report_can_be_deleted():
    rid = _report(_question())
    assert CLIENT.post(f"/api/forecast/reports/{rid}/submit", json={"recipients": ["BM"]}).status_code == 200
    sign_in("dev-forecast-manager")
    assert CLIENT.post(f"/api/forecast/reports/{rid}/review", json={"decision": "rejected", "note": "Wrong weeks"}).status_code == 200
    sign_in("dev-forecast-analyst")
    assert CLIENT.delete(f"/api/forecast/reports/{rid}").status_code == 200


def test_only_the_analyst_deletes():
    run_id = _question()
    for user in ("dev-forecast-manager", "dev-forecast-forecasting"):
        sign_in(user)
        assert CLIENT.delete(f"/api/forecast/runs/{run_id}").status_code == 403
