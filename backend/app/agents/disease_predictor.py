def predict_diseases(symptoms, extracted_values, retrieved_cases):
    predictions = []

    user_terms = set(symptoms + list(extracted_values.values()))

    for case in retrieved_cases:
        payload = case["payload"]

        disease_terms = set(
            payload["symptoms"] + payload["common_lab_findings"]
        )

        matched_terms = list(user_terms.intersection(disease_terms))

        semantic_score = float(case["score"]) * 100

        if len(disease_terms) > 0:
            symptom_match_score = (len(matched_terms) / len(disease_terms)) * 100
        else:
            symptom_match_score = 0

        final_confidence = round(
            (semantic_score * 0.7) + (symptom_match_score * 0.3),
            2
        )
        
        if final_confidence < 50:
            continue

        predictions.append({
            "possible_condition": payload["disease_name"],
            "confidence": final_confidence,
            "semantic_score": round(semantic_score, 2),
            "matched_terms": matched_terms,
            "description": payload["description"],
            "risk_level": payload["risk_level"],
            "recommended_action": payload["recommended_action"]
        })

    predictions = sorted(
    predictions,
    key=lambda item: item["confidence"],
    reverse=True
    )

    # Remove duplicate diseases
    seen = set()
    unique_predictions = []

    for prediction in predictions:
        disease = prediction["possible_condition"]

        if disease not in seen:
            seen.add(disease)
            unique_predictions.append(prediction)

    return unique_predictions