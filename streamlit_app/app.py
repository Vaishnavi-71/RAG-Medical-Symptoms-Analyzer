import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/analyze"

st.set_page_config(page_title="RAG Medical Report Analyzer", page_icon="🩺", layout="wide")

st.markdown("""
<style>
.main-title{font-size:38px;font-weight:800;color:#0f766e;text-align:center}
.subtitle{text-align:center;color:#475569;font-size:17px;margin-bottom:28px}
.warning-box{background-color:#fff7ed;color:#9a3412;padding:14px;border-radius:10px;border-left:5px solid #f97316}
.danger-box{background-color:#fee2e2;color:#991b1b;padding:14px;border-radius:10px;border-left:5px solid #dc2626;font-weight:700}
.condition-card{background-color:#f0fdfa;padding:18px;border-radius:12px;border-left:6px solid #0f766e;margin-bottom:16px}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">RAG Medical Report Analyzer</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Streamlit UI for Medical Report RAG using FastAPI, LangGraph, Qdrant, Gemini, and Diet Recommendations.</div>', unsafe_allow_html=True)

with st.sidebar:
    st.header("Run Checklist")
    st.write("1. Start Qdrant")
    st.code("cd backend\ndocker compose up -d")
    st.write("2. Seed Qdrant")
    st.code("python -m app.vectorstore.seed_qdrant")
    st.write("3. Run Backend")
    st.code("uvicorn app.main:app --reload")
    st.warning("Educational demo only. Not a confirmed medical diagnosis.")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Patient Input")
    symptoms = st.text_area("Enter symptoms", placeholder="Example: I feel fatigue, weakness, dizziness and pale skin.", height=150)
    uploaded_file = st.file_uploader("Upload medical report PDF", type=["pdf"])
    analyze_button = st.button("Analyze Report", type="primary", use_container_width=True)

# with col2:
#     st.subheader("Sample Inputs")
#     with st.expander("Anemia Test"):
#         st.code("I feel fatigue, weakness, dizziness and pale skin.")
#         st.code("PDF values: Hemoglobin: 9.5, RBC Count: 3.8")
#     with st.expander("Diabetes Test"):
#         st.code("I have excessive thirst, fatigue, blurred vision and frequent urination.")
#         st.code("PDF values: Glucose: 165, HbA1c: 7.8")
#     with st.expander("Emergency Test"):
#         st.code("I have fever, cough, chest pain and breathing difficulty.")
#         st.code("PDF values: WBC: 15000")

def call_backend(symptoms_text, pdf_file):
    data = {"symptoms": symptoms_text}
    files = None
    if pdf_file is not None:
        files = {"file": (pdf_file.name, pdf_file.getvalue(), "application/pdf")}
    response = requests.post(API_URL, data=data, files=files, timeout=120)
    response.raise_for_status()
    return response.json()

if analyze_button:
    if not symptoms.strip():
        st.error("Please enter symptoms before analyzing.")
    else:
        try:
            with st.spinner("Analyzing symptoms and report using RAG..."):
                result = call_backend(symptoms, uploaded_file)

            st.divider()
            st.header("Analysis Result")
            st.markdown(f'<div class="warning-box">{result.get("message", "")}</div>', unsafe_allow_html=True)
            if result.get("emergency_warning"):
                st.markdown(f'<div class="danger-box">{result.get("emergency_warning")}</div>', unsafe_allow_html=True)

            possible_conditions = result.get("possible_conditions", [])
            detected_symptoms = result.get("detected_symptoms", [])
            c1, c2, c3 = st.columns(3)
            c1.metric("Risk Level", result.get("risk_level", "Unknown"))
            c2.metric("Possible Conditions", len(possible_conditions))
            c3.metric("Detected Symptoms", len(detected_symptoms))

            st.subheader("Detected Symptoms")
            st.write(", ".join(detected_symptoms) if detected_symptoms else "No known symptoms detected.")

            st.subheader("Abnormal Report Values")
            abnormal_values = result.get("abnormal_report_values", {})
            if abnormal_values:
                st.json(abnormal_values)
            else:
                st.info("No abnormal values detected, or no PDF was uploaded.")

            st.subheader("Possible Conditions")
            if possible_conditions:
                for condition in possible_conditions:
                    matched = condition.get("matched_terms", [])
                    html = f'''
                    <div class="condition-card">
                        <h3>{condition.get("possible_condition", "Unknown")}</h3>
                        <p><b>Confidence:</b> {condition.get("confidence", 0)}%</p>
                        <p><b>Risk:</b> {condition.get("risk_level", "Unknown")}</p>
                        <p>{condition.get("description", "")}</p>
                        <p><b>Matched Terms:</b> {", ".join(matched) if matched else "Similarity-based match"}</p>
                    </div>
                    '''
                    st.markdown(html, unsafe_allow_html=True)
            else:
                st.info("No strong matching conditions found.")

            if result.get("diet_recommendations"):
                st.subheader("Diet Recommendations")
                for disease, diet in result["diet_recommendations"].items():
                    with st.expander(disease, expanded=True):
                        d1, d2 = st.columns(2)
                        with d1:
                            st.write("**Foods to Eat**")
                            for food in diet.get("foods_to_eat", []):
                                st.write(f"✅ {food}")
                        with d2:
                            st.write("**Foods to Avoid**")
                            avoid = diet.get("foods_to_avoid", [])
                            if avoid:
                                for food in avoid:
                                    st.write(f"❌ {food}")
                            else:
                                st.write("No specific foods listed to avoid.")

            st.subheader("Explanation")
            st.write(result.get("ai_explanation", "No explanation available."))

            st.subheader("Recommendations")
            for item in result.get("recommendations", []):
                st.write(f"• {item}")

            st.error(result.get("medical_disclaimer", "Please consult a qualified doctor."))

            with st.expander("Raw JSON Response"):
                st.json(result)

        except requests.exceptions.ConnectionError:
            st.error("Backend is not running. Start it with: uvicorn app.main:app --reload")
        except Exception as e:
            st.error("Something went wrong.")
            st.code(str(e))
