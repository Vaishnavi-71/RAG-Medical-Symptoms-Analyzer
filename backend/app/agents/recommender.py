def generate_recommendations(risk_level, predictions):
    recommendations = []

    if risk_level == "High":
        recommendations.append("Please consult a doctor as soon as possible.")
        recommendations.append("If symptoms are severe, visit emergency care immediately.")

    elif risk_level == "Medium":
        recommendations.append("Book a medical consultation for proper diagnosis.")
        recommendations.append("Track symptoms and report values regularly.")

    else:
        recommendations.append("Maintain a healthy lifestyle and monitor symptoms.")

    for prediction in predictions:
        recommendations.append(prediction["recommended_action"])

    return list(dict.fromkeys(recommendations))
