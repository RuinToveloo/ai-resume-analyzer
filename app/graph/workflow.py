from langgraph.graph import StateGraph

from app.graph.nodes import align_keywords, generate_recommendations, parse_resume
from app.graph.state import AnalysisState


def build_workflow() -> StateGraph:
    graph = StateGraph(AnalysisState)

    graph.add_node("parse_resume", parse_resume)
    graph.add_node("align_keywords", align_keywords)
    graph.add_node("generate_recommendations", generate_recommendations)

    graph.set_entry_point("parse_resume")
    graph.add_edge("parse_resume", "align_keywords")
    graph.add_edge("align_keywords", "generate_recommendations")
    graph.set_finish_point("generate_recommendations")

    return graph.compile()


workflow = build_workflow()
