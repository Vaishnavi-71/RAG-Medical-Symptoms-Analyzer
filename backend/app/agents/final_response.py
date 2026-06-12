from app.agents.llm_explainer import generate_llm_explanation


def create_final_response(state):
    llm_explanation = generate_llm_explanation(state)

    emergency_warning = None

    emergency_symptoms = [
        "chest pain",
        "breathing difficulty",
        "fainting",
        "stroke symptoms"
    ]

    for symptom in state["symptoms"]:
        if symptom in emergency_symptoms:
            emergency_warning = (
                "Emergency warning: Your symptoms may need urgent medical attention. "
                "Please contact emergency care immediately."
            )

    return {
        "message": "This is not a confirmed diagnosis. These are possible conditions based on symptom and report similarity.",
        "risk_level": state["risk_level"],
        "diet_recommendations": state["diet_plan"],
        "emergency_warning": emergency_warning,
        "detected_symptoms": state["symptoms"],
        "abnormal_report_values": state["extracted_values"],
        "possible_conditions": state["predicted_conditions"],
        "recommendations": state["recommendations"],
        "ai_explanation": llm_explanation,
        "medical_disclaimer": "Please consult a qualified doctor for diagnosis and treatment."
    }