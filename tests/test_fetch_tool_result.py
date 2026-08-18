from agent.utils.fetch_tool_result import get_tool_result


def test_returns_matching_tool_result():
  results = [
    {"tool_name": "get_incident", "result": {"case_id": "INC-1"}},
    {"tool_name": "get_incident_duration", "result": {"hours": 4}},
  ]
  assert get_tool_result(results, "get_incident_duration") == {"hours": 4}


def test_returns_none_when_tool_missing():
  results = [{"tool_name": "get_incident", "result": {"case_id": "INC-1"}}]
  assert get_tool_result(results, "get_incident_timeline") is None


def test_returns_first_match_when_duplicated():
  results = [
    {"tool_name": "get_incident", "result": "first"},
    {"tool_name": "get_incident", "result": "second"},
  ]
  assert get_tool_result(results, "get_incident") == "first"


def test_empty_results_returns_none():
  assert get_tool_result([], "get_incident") is None
