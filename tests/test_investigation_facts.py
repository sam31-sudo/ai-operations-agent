from agent.schemas.investigation_facts import InvestigationFacts


def test_all_fields_default_to_none():
  facts = InvestigationFacts()
  assert facts.case_id is None
  assert facts.priority is None
  assert facts.customer_satisfaction is None
  assert facts.resolution_duration_hours is None
  assert facts.total_personnel is None
  assert facts.error_message is None


def test_populated_facts_roundtrip():
  facts = InvestigationFacts(
    case_id="INC-42",
    priority="high",
    reporter="alice",
    customer_satisfaction=5,
    resolution_duration_hours=1.5,
    total_personnel=3,
    number_of_handoffs=1,
    support_levels_involved=2,
    escalation_count=1,
  )
  payload = facts.model_dump()
  restored = InvestigationFacts(**payload)
  assert restored == facts


def test_rejects_wrong_types():
  import pydantic

  try:
    InvestigationFacts(customer_satisfaction="not-an-int")
  except pydantic.ValidationError:
    return
  raise AssertionError("expected ValidationError for non-int customer_satisfaction")
