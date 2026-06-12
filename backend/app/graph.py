from langgraph.graph import StateGraph, END
from app.agents.diet_recommender import generate_diet_plan

from app.models import MedicalState
from app.agents.report_extractor import extract_abnormal_values
from app.agents.symptom_analyzer import analyze_symptoms
from app.agents.rag_retriever import retrieve_similar_cases
from app.agents.disease_predictor import predict_diseases
from app.agents.risk_assessor import assess_risk
from app.agents.recommender import generate_recommendations
from app.agents.final_response import create_final_response


def coordinator_node(state: MedicalState):
    return state


def report_extraction_node(state: MedicalState):
    if state.get("report_text"):
        state["extracted_values"] = extract_abnormal_values(state["report_text"])
    else:
        state["extracted_values"] = {}

    return state


def symptom_analyzer_node(state: MedicalState):
    state["symptoms"] = analyze_symptoms(state["user_input"])
    return state


def rag_retrieval_node(state: MedicalState):
    state["retrieved_cases"] = retrieve_similar_cases(
        state["symptoms"],
        state["extracted_values"]
    )
    return state


def disease_prediction_node(state: MedicalState):
    state["predicted_conditions"] = predict_diseases(
        state["symptoms"],
        state["extracted_values"],
        state["retrieved_cases"]
    )
    return state


def risk_assessment_node(state: MedicalState):
    state["risk_level"] = assess_risk(
        state["symptoms"],
        state["predicted_conditions"]
    )
    return state

def diet_node(state):
    state["diet_plan"] = generate_diet_plan(
        state["predicted_conditions"]
    )
    return state

def recommendation_node(state: MedicalState):
    state["recommendations"] = generate_recommendations(
        state["risk_level"],
        state["predicted_conditions"]
    )
    return state


def final_response_node(state: MedicalState):
    state["final_answer"] = create_final_response(state)
    return state


def build_graph():
    workflow = StateGraph(MedicalState)

    workflow.add_node("coordinator", coordinator_node)
    workflow.add_node("report_extraction", report_extraction_node)
    workflow.add_node("symptom_analyzer", symptom_analyzer_node)
    workflow.add_node("rag_retrieval", rag_retrieval_node)
    workflow.add_node("disease_prediction", disease_prediction_node)
    workflow.add_node("risk_assessment", risk_assessment_node)
    workflow.add_node("diet_recommendation",diet_node)
    workflow.add_node("recommendation", recommendation_node)
    workflow.add_node("final_response", final_response_node)

    workflow.set_entry_point("coordinator")

    workflow.add_edge("coordinator", "report_extraction")
    workflow.add_edge("report_extraction", "symptom_analyzer")
    workflow.add_edge("symptom_analyzer", "rag_retrieval")
    workflow.add_edge("rag_retrieval", "disease_prediction")
    workflow.add_edge("disease_prediction", "risk_assessment")
    workflow.add_edge("risk_assessment","diet_recommendation")
    workflow.add_edge("diet_recommendation","recommendation")    
    workflow.add_edge("recommendation", "final_response")
    workflow.add_edge("final_response", END)

    return workflow.compile()
