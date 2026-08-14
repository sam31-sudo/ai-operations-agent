from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.postgres import PostgresSaver
from orchestration.state import WorkflowState
from orchestration.nodes import facts_node, analysis_node, report_node


def get_graph(checkpointer):
  graph_builder = StateGraph(WorkflowState)

  graph_builder.add_node("facts", facts_node)
  graph_builder.add_node("analysis", analysis_node)
  graph_builder.add_node("report", report_node)

  graph_builder.add_edge(START, "facts")
  graph_builder.add_edge("facts", "analysis")
  graph_builder.add_edge("analysis", "report")
  graph_builder.add_edge("report", END)

  return graph_builder.compile(checkpointer=checkpointer)
