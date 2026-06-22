<img width="1536" height="1024" alt="image" src="https://github.com/user-attachments/assets/4735750e-197a-4619-bf9d-9568ab5b1de2" /># MediBot – AI Knowledge Assistant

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

<img width="1536" height="1024" alt="image" src="https://github.com/user-attachments/assets/f0ea8017-0d65-453c-8e3b-539c4f87a11b" />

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


<img width="1897" height="940" alt="image" src="https://github.com/user-attachments/assets/4404d8f8-9808-45f1-81a9-7dd7439c824f" />
<img width="1895" height="866" alt="image" src="https://github.com/user-attachments/assets/0f2a039c-cfbb-4106-99bc-337e5b365391" />
<img width="587" height="525" alt="image" src="https://github.com/user-attachments/assets/734f35bc-6468-4a98-9f40-b3cfd58b85ce" />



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
