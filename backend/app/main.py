import os
import shutil

from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware

from app.graph import build_graph
from app.models import ChatRequest
from app.agents.report_extractor import extract_text_from_pdf

app = FastAPI(title="RAG Medical Report Analyzer")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

medical_graph = build_graph()


@app.get("/")
def home():
    return {
        "message": "RAG Medical Report Analyzer API is running"
    }


@app.post("/analyze")
async def analyze_medical_report(
    symptoms: str = Form(...),
    file: UploadFile = File(None)
):
    report_text = None

    if file:
        os.makedirs("uploads", exist_ok=True)
        file_path = f"uploads/{file.filename}"

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        if file.filename.lower().endswith(".pdf"):
            report_text = extract_text_from_pdf(file_path)
        else:
            report_text = ""

    initial_state = {
        "user_input": symptoms,
        "report_text": report_text,
        "extracted_values": {},
        "symptoms": [],
        "retrieved_cases": [],
        "predicted_conditions": [],
        "risk_level": "Low",
        "diet_plan": {},
        "recommendations": [],
        "final_answer": {}
    }

    result = medical_graph.invoke(initial_state)

    return result["final_answer"]


@app.post("/chat")
async def chat_with_report(request: ChatRequest):
    initial_state = {
        "user_input": request.symptoms,
        "report_text": request.report_text,
        "extracted_values": {},
        "symptoms": [],
        "retrieved_cases": [],
        "predicted_conditions": [],
        "risk_level": "Low",
        "diet_plan": {},
        "recommendations": [],
        "final_answer": {}
    }

    result = medical_graph.invoke(initial_state)

    return result["final_answer"]
