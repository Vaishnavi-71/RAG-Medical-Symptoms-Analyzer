# RAG Medical Report Analyzer

A beginner-friendly production-style AI healthcare project using:

- FastAPI backend
- React frontend
- LangGraph workflow
- Qdrant vector database
- RAG retrieval
- Gemini LLM
- AutoGen agent setup
- PDF medical report upload
- Symptom-based possible condition matching

> Safety note: This app does not give confirmed diagnosis. It only suggests possible conditions based on symptom and report similarity.

---

## Architecture

```text
User
 ↓
React Frontend
 ↓
FastAPI Backend
 ↓
LangGraph Workflow
 ↓
Coordinator Agent
 ↓
Report Extraction Agent
 ↓
Symptom Analyzer Agent
 ↓
RAG Retriever Agent → Qdrant Vector DB
 ↓
Disease Prediction Agent
 ↓
Risk Assessment Agent
 ↓
Recommendation Agent
 ↓
Final Response Agent
```

---

## How to Run

### 1. Start Qdrant

```bash
cd backend
docker compose up -d
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create `.env` file:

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

Open API docs:

```text
http://127.0.0.1:8000/docs
```

### 3. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Open:

```text
http://localhost:5173
```

---

## Example Symptoms

```text
I feel tired, weak, dizzy and my skin looks pale.
```

Example report text:

```text
Hemoglobin: 9.5
```

Possible result:

```text
Possible condition: Anemia
Risk: Medium
Reason: fatigue, weakness, dizziness, low hemoglobin matched with similar records.
```

---

## Important Medical Safety

This application is for educational and assistance purposes only.  
It does not replace a qualified doctor, medical diagnosis, or emergency care.
