from typing import TypedDict, List, Dict, Any, Optional
from pydantic import BaseModel


class MedicalState(TypedDict):
    user_input: str
    report_text: Optional[str]
    extracted_values: Dict[str, Any]
    symptoms: List[str]
    retrieved_cases: List[Dict[str, Any]]
    predicted_conditions: List[Dict[str, Any]]
    risk_level: str
    diet_plan: Dict[str, Any]
    recommendations: List[str]
    final_answer: Dict[str, Any]


class ChatRequest(BaseModel):
    symptoms: str
    report_text: str | None = None
