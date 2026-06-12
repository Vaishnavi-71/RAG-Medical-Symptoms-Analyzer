import os

from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient


# AutoGen currently has stronger direct examples for OpenAI-style clients.
# This setup is included as an extension layer.
# Main project execution is handled by LangGraph.
# You can later connect AutoGen agents for deeper agent discussions.

model_client = OpenAIChatCompletionClient(
    model="gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY", "replace_if_using_openai")
)

coordinator_agent = AssistantAgent(
    name="CoordinatorAgent",
    model_client=model_client,
    system_message="Coordinate medical report analysis tasks safely."
)

medical_report_agent = AssistantAgent(
    name="MedicalReportAgent",
    model_client=model_client,
    system_message="Explain medical report findings in simple language. Never give confirmed diagnosis."
)

risk_agent = AssistantAgent(
    name="RiskAssessmentAgent",
    model_client=model_client,
    system_message="Classify risk as Low, Medium, or High."
)

recommendation_agent = AssistantAgent(
    name="RecommendationAgent",
    model_client=model_client,
    system_message="Give safe general health recommendations and suggest doctor consultation."
)
