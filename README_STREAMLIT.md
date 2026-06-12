# RAG Medical Report Analyzer - Streamlit UI Version

This version replaces the React frontend with a Streamlit UI.

## Stack

- FastAPI backend
- Streamlit UI
- LangGraph workflow
- Qdrant vector database
- RAG retrieval
- Gemini explanation
- PDF medical report upload
- Diet recommendations

## Run Qdrant

```bash
cd backend
docker compose up -d
```

## Run Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create `.env` from `.env.example`:

```env
QDRANT_URL=http://localhost:6333
QDRANT_COLLECTION=medical_diseases
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
```

Seed Qdrant:

```bash
python -m app.vectorstore.seed_qdrant
```

Run backend:

```bash
uvicorn app.main:app --reload
```

## Run Streamlit UI

Open a new terminal:

```bash
cd streamlit_app
pip install -r requirements.txt
streamlit run app.py
```

Streamlit runs at:

```text
http://localhost:8501
```

## Sample Input

```text
I feel fatigue, weakness, dizziness and pale skin.
```

Sample PDF values:

```text
Hemoglobin: 9.5
RBC Count: 3.8
```

Expected output:

```text
Anemia
Iron Deficiency
Medium Risk
Diet Recommendations
```

This project is for educational use only. It does not provide confirmed medical diagnosis.
