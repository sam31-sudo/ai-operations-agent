from agent.services.facts_extractor import build_investigation_facts


def _incident(**overrides):
  base = {
    "case_id": "INC-100",
    "priority": "high",
    "reporter": "alice",
    "customer_satisfaction": 4,
  }
  base.update(overrides)
  return base


def _duration(opened="2026-01-01T00:00:00", closed="2026-01-01T02:30:00"):
  return {"opened_at": opened, "closed_at": closed}


def test_error_when_incident_missing():
  facts = build_investigation_facts(None, _duration(), [])
  assert facts.error_message == "Incident not found"
  assert facts.case_id is None


def test_error_when_incident_has_error_key():
  facts = build_investigation_facts({"error": "not found"}, _duration(), [])
  assert facts.error_message == "Incident not found"


def test_error_when_duration_has_error_key():
  facts = build_investigation_facts(_incident(), {"error": "missing"}, [])
  assert facts.error_message == "Incident not found"


def test_resolution_duration_hours():
  facts = build_investigation_facts(
    _incident(),
    _duration("2026-01-01T00:00:00", "2026-01-01T04:00:00"),
    [{"event_type": "opened", "resolver": "bob"}],
  )
  assert facts.resolution_duration_hours == 4.0


def test_counts_unique_personnel_and_levels():
  timeline = [
    {"event_type": "opened at level 1", "resolver": "alice"},
    {"event_type": "escalate to level 2", "resolver": "bob"},
    {"event_type": "level 3 review", "resolver": "carol"},
    {"event_type": "solved at level 3", "resolver": "carol"},
  ]
  facts = build_investigation_facts(_incident(), _duration(), timeline)
  assert facts.total_personnel == 3
  assert facts.support_levels_involved == 3
  assert facts.escalation_count == 1
  assert facts.final_resolver == "carol"


def test_handoff_count_increments_on_resolver_change():
  # Timeline is walked in reverse; a handoff is counted when the active
  # resolver differs from the previous non-empty resolver.
  timeline = [
    {"event_type": "opened at level 1", "resolver": "alice"},
    {"event_type": "assigned at level 1", "resolver": "bob"},
    {"event_type": "solved at level 1", "resolver": "alice"},
  ]
  facts = build_investigation_facts(_incident(), _duration(), timeline)
  # reversed order: alice, bob, alice → two changes after loop starts
  assert facts.number_of_handoffs == 2


def test_final_resolver_uses_solved_event():
  timeline = [
    {"event_type": "opened", "resolver": "alice"},
    {"event_type": "solved by team", "resolver": "BOB"},
  ]
  facts = build_investigation_facts(_incident(), _duration(), timeline)
  assert facts.final_resolver == "bob"


def test_carries_incident_fields_into_facts():
  incident = _incident(case_id="INC-777", priority="critical", reporter="ops")
  facts = build_investigation_facts(incident, _duration(), [])
  assert facts.case_id == "INC-777"
  assert facts.priority == "critical"
  assert facts.reporter == "ops"
  assert facts.customer_satisfaction == 4
