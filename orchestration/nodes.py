from orchestration.state import WorkflowState
from agent.services.analyzer import analyze_incident
from agent.services.facts_extractor import build_investigation_facts
from agent.services.report_generator import generate_report


def facts_node(state: WorkflowState):
  state['facts'] = build_investigation_facts(
    state['incident'],
    state['duration'],
    state['timeline'],
  )
  return state


def analysis_node(state: WorkflowState):
  state['analysis'] = analyze_incident(state['facts'])
  return state


def report_node(state: WorkflowState):
  state['report'] = generate_report(state['facts'], state['analysis'])
  return state
