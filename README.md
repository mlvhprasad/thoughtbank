
# ThoughtBank 🧠

**Your Personal AI-Powered Knowledge Assistant**

ThoughtBank is a local-first AI knowledge management application that helps users save notes, search their knowledge semantically, and ask questions about their saved information using Retrieval-Augmented Generation (RAG).

Instead of relying on general AI knowledge, ThoughtBank retrieves relevant information from the user's own notes and generates answers grounded in that content, with source references.

## Features

- **Save Notes:** Create and store personal notes.
- **Semantic Search:** Find relevant notes based on meaning rather than exact keyword matches.
- **AI Question Answering:** Ask natural-language questions about saved knowledge.
- **Source References:** View which saved notes were used to generate an answer.
- **Local LLM:** Generate responses using Qwen 2.5 1.5B through Ollama.
- **Relevance Validation:** Filter retrieved notes before generating answers.
- **Controlled Tool Execution:** Use an allowlisted retrieval tool.
- **Failure Handling:** Handle unavailable LLM services and unsupported questions.

## Tech Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI |
| Database | SQLite |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Search | FAISS |
| LLM | Qwen 2.5 1.5B |
| LLM Runtime | Ollama |
| Language | Python |
| Testing | Python unittest |

## Architecture

```text
              USER
                |
                v
        STREAMLIT FRONTEND
                |
                v
          FASTAPI BACKEND
                |
         +------+------+
         |             |
         v             v
     SQLite DB     ORCHESTRATOR
                       |
                       v
                RETRIEVAL TOOL
                       |
                       v
                  FAISS SEARCH
                       |
                       v
                RELEVANT NOTES
                       |
                       v
                CONTEXT BUILDER
                       |
                       v
                  RAG PROMPT
                       |
                       v
                 OLLAMA / QWEN
                       |
                       v
                ANSWER + SOURCES
                       |
                       v
                 STREAMLIT UI
```

## Project Structure

```text
thoughtbank/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── llm.py
│   ├── rag.py
│   ├── orchestrator.py
│   └── tools.py
│
├── frontend/
│   └── app.py
│
├── tests/
│   ├── test_retrieval.py
│   ├── test_rag.py
│   ├── test_sources.py
│   ├── test_tools.py
│   ├── test_orchestrator.py
│   ├── test_groundedness.py
│   └── test_benchmark.py
│
├── data/
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd thoughtbank
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Install Ollama

Download Ollama from:

https://ollama.com/

Pull the required model:

```bash
ollama pull qwen2.5:1.5b
```

Make sure the Ollama service is running before asking questions.

### 5. Start the backend

```bash
python -m uvicorn backend.main:app --reload
```

Backend API:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

### 6. Start the frontend

Open another terminal, activate the virtual environment, and run:

```bash
python -m streamlit run frontend/app.py
```

Open:

http://localhost:8501

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Health check |
| POST | `/notes` | Create a note |
| GET | `/notes` | Retrieve all notes |
| GET | `/notes/{note_id}` | Retrieve one note |
| PUT | `/notes/{note_id}` | Update a note |
| DELETE | `/notes/{note_id}` | Delete a note |
| POST | `/ask` | Ask a question |

## Evaluation

ThoughtBank was evaluated using a small manually labelled dataset of six retrieval questions.

### Retrieval Benchmark

| Top K | Recall | Precision | Hit Rate | Avg. Retrieval Time |
|---|---:|---:|---:|---:|
| 1 | 66.67% | 100% | 100% | 33.43 ms |
| 3 | 77.78% | 44.44% | 100% | 25.31 ms |
| 5 | 77.78% | 26.67% | 100% | 25.44 ms |

Top K = 3 was selected because it achieved better recall than Top K = 1 without the additional irrelevant results returned at Top K = 5.

### Groundedness Checks

- Four answerable question checks passed.
- One unsupported question abstention check passed.
- Total: 5/5 checks passed.

These are preliminary, lightweight evaluation results and not a guarantee of general answer accuracy.

## Design Decisions

- **Local-first processing:** Notes and inference remain on the local machine.
- **FAISS:** Enables efficient similarity-based vector retrieval.
- **SQLite:** Provides lightweight persistent storage for notes and embeddings.
- **RAG:** Grounds generated responses in retrieved personal knowledge.
- **Orchestration:** Separates retrieval, relevance validation, context construction and generation.
- **Controlled tools:** Restricts tool execution to explicitly allowed operations.

## Limitations and Future Improvements

- Evaluation dataset is currently small.
- Embedding model comparisons have not yet been performed.
- Memory consumption and full end-to-end latency have not been benchmarked.
- Current implementation focuses on text notes.
- Future improvements could include document ingestion, larger evaluation datasets, improved retrieval strategies and additional embedding models.

## Author

Developed as a personal AI engineering portfolio project.

**ThoughtBank — Your personal knowledge, searchable with AI.**
