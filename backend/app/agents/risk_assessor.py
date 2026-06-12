def assess_risk(symptoms, predictions):
    emergency_symptoms = [
        "chest pain",
        "breathing difficulty",
        "fainting",
        "stroke symptoms"
    ]

    for symptom in symptoms:
        if symptom in emergency_symptoms:
            return "High"

    if not predictions:
        return "Low"

    if any(prediction["risk_level"] == "High" for prediction in predictions):
        return "High"

    if any(prediction["risk_level"] == "Medium" for prediction in predictions):
        return "Medium"

    return "Low"
