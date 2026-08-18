from agent.tools.tools_registry import ALLOWED_TOOLS, tools_registry


def test_registry_keys_match_allowed_tools():
  assert set(tools_registry.keys()) == set(ALLOWED_TOOLS)


def test_every_registered_tool_is_callable():
  for name, tool in tools_registry.items():
    assert callable(tool), f"{name} is not callable"


def test_expected_tools_present():
  expected = {"get_incident", "get_incident_duration", "get_incident_timeline"}
  assert expected.issubset(tools_registry.keys())
