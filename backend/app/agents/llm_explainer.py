import google.generativeai as genai

from app.config import GEMINI_API_KEY, GEMINI_MODEL


def generate_llm_explanation(state):
    if not GEMINI_API_KEY:
        return "Gemini API key is not configured, so rule-based explanation is shown."

    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel(GEMINI_MODEL)

    prompt = f"""
You are a careful medical AI assistant.

Rules:
- Do not give confirmed diagnosis.
- Use phrase "possible condition".
- Be simple and student-project friendly.
- Recommend doctor consultation.
- Mention emergency care for severe symptoms.

State:
Symptoms: {state.get("symptoms")}
Abnormal Report Values: {state.get("extracted_values")}
Predictions: {state.get("predicted_conditions")}
Risk Level: {state.get("risk_level")}

Generate a short explanation.
"""

    response = model.generate_content(prompt)
    return response.text
