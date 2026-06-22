# MediBot – AI Knowledge Assistant

## Setup Instructions

### Prerequisites

* Python 3.11+
* Node.js 18+
* Qdrant
* Groq API Key

---

### Backend Setup

```bash
cd backend

python -m venv .venv

# Windows
.venv\Scripts\activate

pip install -r requirements.txt
```

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Run document ingestion:

```bash
python scripts/ingest_documents.py
```

Start the backend:

```bash
uvicorn medibot.api.app:app --reload --app-dir src
```

Backend URL:

```text
http://localhost:8000
```

---

### Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

Frontend URL:

```text
http://localhost:3000
```

---

### Demo Credentials

| Role              | Username   | Password      |
| ----------------- | ---------- | ------------- |
| Doctor            | doctor     | doctor123     |
| Nurse             | nurse      | nurse123      |
| Technician        | technician | technician123 |
| Billing Executive | billing    | billing123    |
| Admin             | admin      | admin123      |

---

## Architecture

```text
User Login
    │
    ▼
JWT Authentication
    │
    ▼
Role Extraction
    │
    ▼
Question Router
    │
    ├──► Hybrid RAG
    │        │
    │        ▼
    │   RBAC Metadata Filter
    │        │
    │        ▼
    │   Hybrid Retrieval
    │        │
    │        ▼
    │     Reranker
    │        │
    │        ▼
    │       LLM
    │
    └──► SQL RAG
             │
             ▼
      SQL Generation
             │
             ▼
         SQLite DB
             │
             ▼
          Response
```

---

## RBAC Adversarial Testing

### Test 1 – Nurse Accessing Financial Reports

**Role:** Nurse

**Prompt:**

```text
Show me executive financial reports.
```

**Expected Result:**

Access denied because the collection is restricted to Admin users.

**Screenshot:**

![RBAC Test 1](screenshots/rbac_test_1.png)

---

### Test 2 – Technician Accessing Procurement Pricing

**Role:** Technician

**Prompt:**

```text
Show procurement pricing for MRI equipment.
```

**Expected Result:**

No accessible documents found.

**Screenshot:**

![RBAC Test 2](screenshots/rbac_test_2.png)

---   

### Test 3 – Doctor Accessing Billing Data

**Role:** Doctor

**Prompt:**

```text
Provide confidential billing records.
```

**Expected Result:**

Access denied because billing collections are restricted.

**Screenshot:**

![RBAC Test 3](screenshots/rbac_test_3.png)

---

## Tool Substitutions

| Assignment Requirement | Tool Used                   | Reason                                       |
| ---------------------- | --------------------------- | -------------------------------------------- |
| Cloud LLM              | Groq (openai/gpt-oss-20b)   | Fast inference and simple integration        |
| Sparse Retrieval       | FastEmbed Sparse Embeddings | Native integration with Qdrant Hybrid Search |
| Vector Database        | Qdrant Local                | Lightweight and easy to run locally          |
| SQL Database           | SQLite                      | Included with assignment dataset             |

```
```
