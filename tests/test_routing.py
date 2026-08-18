from agent.schemas.incident_analysis import IncidentAnalysis
from orchestration.nodes import route_after_analysis, route_after_required_approval


def test_high_severity_routes_to_required_approval():
  state = {"analysis": IncidentAnalysis(severity="high", summary="s")}
  assert route_after_analysis(state) == "required_approval"


def test_non_high_severity_routes_to_report():
  for severity in ("low", "medium", "critical", None):
    state = {"analysis": IncidentAnalysis(severity=severity, summary="s")}
    assert route_after_analysis(state) == "report"


def test_approved_routes_to_report():
  state = {"approval_status": "approved"}
  assert route_after_required_approval(state) == "report"


def test_rejected_routes_to_manual_review():
  state = {"approval_status": "rejected"}
  assert route_after_required_approval(state) == "manual_review"


def test_missing_approval_routes_to_manual_review():
  state = {"approval_status": None}
  assert route_after_required_approval(state) == "manual_review"
