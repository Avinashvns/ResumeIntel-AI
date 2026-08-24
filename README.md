# ResumeIntel AI

### MCP-Enabled Agentic RAG Resume Intelligence System

ResumeIntel AI is a full-stack GenAI application that analyzes a candidate's resume against a given job description using **Retrieval-Augmented Generation (RAG)**, **LangGraph-based agentic workflows**, and **MCP-based tool integration**.

The system processes resume PDFs, extracts structured candidate information, analyzes job requirements, performs semantic skill and experience matching, calculates a resume-job match score, and generates actionable recommendations.

---

## 🎯 Problem

Recruiters and candidates often need to manually compare resumes with job descriptions.

Traditional keyword-based matching can miss:

- Semantic similarity between skills
- Relevant project experience
- Transferable experience
- Missing or weak skills
- Context behind candidate experience

ResumeIntel AI addresses this problem using modern **LLM, RAG, Agentic AI, and MCP-based architectures**.

---

## 💡 Solution

ResumeIntel AI follows an Agentic RAG architecture:

```text
                         User
                           │
                           ▼
                     Next.js UI
                           │
                           ▼
                     FastAPI API
                           │
                           ▼
                  Agentic Analysis
                     │         │
                     ▼         ▼
                   RAG       MCP Tools
                     │         │
                     ▼         ▼
                  FAISS     MCP Layer
                     │         │
                     └────┬────┘
                          │
                          ▼
                     LLM Layer
                          │
                          ▼
                   Job Analysis
                          │
                          ▼
                    Final Result

The system combines deterministic matching logic with LLM-powered analysis to produce structured and explainable resume-job insights.

🚀 Core Features
Resume Intelligence
PDF resume upload
Resume file validation
PDF text extraction
Resume profile extraction
Skill normalization
Experience extraction
Structured resume representation
RAG Pipeline
Hugging Face sentence-transformer embeddings
FAISS vector store
Semantic retrieval
Top-K retrieval
Resume context retrieval
Grounded LLM processing
Agentic AI
Agent-based analysis workflow
Retrieval workflow
Reasoning workflow
Context-aware processing
Multi-stage analysis
Agent activity tracking
MCP Integration

ResumeIntel AI includes MCP-based tool integration for standardized tool communication between the AI workflow and external capabilities.

The MCP layer is designed around tools such as:

MCP Server
│
├── Resume Search
│
├── Job Requirement Retrieval
│
└── Analysis Operations

MCP provides a standardized interface for integrating tools with AI agents.

Job Intelligence

The system generates:

Overall match score
Skill match score
Experience match score
Matched skills
Missing skills
Matched experience
Unmatched experience
Job requirements
Resume profile
Personalized recommendations
Analysis activity
Full-Stack Application
Next.js frontend
React
TypeScript
Tailwind CSS
FastAPI backend
REST API
Responsive analysis dashboard
Loading states
Error states
API validation
🏗️ Technology Stack
Frontend
Next.js
React
TypeScript
Tailwind CSS
Backend
Python
FastAPI
Pydantic
Uvicorn
GenAI / LLM
LangChain
LangGraph
Ollama
Qwen3 4B
RAG
Hugging Face Sentence Transformers
FAISS
PyMuPDF
Semantic Retrieval
Agent Tooling
MCP
Testing
Pytest
Development & Infrastructure
Git
GitHub
Conda
Docker
Docker Desktop
📂 Project Structure
ResumeIntel-AI/
│
├── backend/
│   │
│   ├── app/
│   │   ├── api/
│   │   ├── config/
│   │   ├── ingestion/
│   │   ├── retrieval/
│   │   ├── rag/
│   │   ├── agent/
│   │   ├── mcp/
│   │   ├── llm/
│   │   └── job/
│   │
│   ├── tests/
│   │
│   ├── main.py
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── .env.example
│   └── .gitignore
│
├── frontend/
│   ├── app/
│   ├── components/
│   ├── public/
│   └── package.json
│
├── data/
│   ├── resumes/
│   └── vector_store/
│
├── docs/
│
├── .gitignore
└── README.md
🔄 Resume Intelligence Pipeline
Resume PDF
    │
    ▼
Resume Upload
    │
    ▼
PDF Text Extraction
    │
    ▼
Resume Profile Extraction
    │
    ▼
Skill Normalization
    │
    ▼
Resume Experience Extraction
    │
    ▼
Embedding Generation
    │
    ▼
FAISS Vector Store
    │
    ▼
Semantic Retrieval
    │
    ▼
Relevant Resume Context
    │
    ▼
Job Description Parsing
    │
    ▼
Skill Matching
    │
    ▼
Experience Matching
    │
    ▼
Match Score Calculation
    │
    ▼
Recommendation Generation
    │
    ▼
Final Analysis
🤖 Agentic Workflow

The analysis workflow coordinates multiple stages of resume and job analysis.

START
  │
  ▼
Resume Profile Extraction
  │
  ▼
Job Description Parsing
  │
  ▼
Skill Matching
  │
  ▼
Experience Matching
  │
  ▼
Match Score Calculation
  │
  ▼
Recommendation Generation
  │
  ▼
FINAL RESULT

The frontend exposes the execution stages through the Agent Activity section.

Example stages:

✓ Resume Profile Extraction
✓ Job Description Parsing
✓ Skill Matching
✓ Experience Matching
✓ Match Score Calculation
✓ Recommendation Generation
🔌 MCP Architecture

ResumeIntel AI uses the Model Context Protocol (MCP) for standardized AI tool integration.

The MCP architecture provides a consistent interface between the agentic workflow and tools.

Conceptually:

                    AI Agent
                       │
                       ▼
                  MCP Interface
                       │
             ┌─────────┼─────────┐
             ▼         ▼         ▼
        Resume Tool  Job Tool  Analysis Tool

This architecture allows additional tools to be integrated without tightly coupling the agent to individual implementations.

📊 Analysis Output

ResumeIntel AI produces a structured analysis containing:

Overall Match Score
        │
        ├── Skill Match Score
        │
        ├── Experience Match Score
        │
        ├── Matched Skills
        │
        ├── Missing Skills
        │
        ├── Matched Experience
        │
        ├── Unmatched Experience
        │
        ├── Recommendations
        │
        └── Agent Activity
💻 Local Development
Requirements

Recommended environment:

Python 3.12+
Node.js
Conda
Git
Ollama
Qwen3 4B
Docker Desktop

An NVIDIA GPU is recommended for local LLM inference, although the exact performance depends on the available hardware.

ResumeIntel AI currently uses:

Ollama
   ↓
Qwen3 4B

for local LLM inference.

⚙️ Backend Setup

Navigate to the backend:

cd backend

Create the Conda environment:

conda create -n resumeintel python=3.12 -y

Activate it:

conda activate resumeintel

Install dependencies:

pip install -r requirements.txt
🧠 Ollama Setup

Install Ollama and make sure it is running.

Pull the Qwen3 4B model:

ollama pull qwen3:4b

Verify:

ollama list

The model should appear in the installed model list.

🔐 Environment Configuration

Create a local .env file inside backend/.

Use .env.example as the template.

Example configuration:

APP_NAME=ResumeIntel AI
APP_VERSION=0.1.0
ENVIRONMENT=development

OLLAMA_BASE_URL=http://localhost:11434
LLM_MODEL=qwen3:4b

EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

FAISS_INDEX_PATH=../data/vector_store

The real .env file is intentionally excluded from Git.

Never commit secrets or local environment configuration to GitHub.

🚀 Run Backend

From the backend directory:

uvicorn main:app --reload

Backend:

http://127.0.0.1:8000

Swagger documentation:

http://127.0.0.1:8000/docs

Health endpoint:

http://127.0.0.1:8000/api/v1/health

Example health response:

{
  "status": "healthy",
  "service": "ResumeIntel AI",
  "version": "0.1.0",
  "environment": "development"
}
🖥️ Frontend Setup

Open a second terminal.

Navigate to the frontend:

cd frontend

Install dependencies:

npm install

Run the development server:

npm run dev

Frontend:

http://localhost:3000

The Next.js frontend communicates with the FastAPI backend through REST APIs.

🔬 Using ResumeIntel AI

The typical workflow is:

1. Start Ollama
       ↓
2. Start FastAPI backend
       ↓
3. Start Next.js frontend
       ↓
4. Open the frontend
       ↓
5. Upload a resume PDF
       ↓
6. Enter a job description
       ↓
7. Start analysis
       ↓
8. View resume-job match results

The dashboard displays:

Overall match
Skill match
Experience match
Matched skills
Missing skills
Experience analysis
Recommendations
Agent activity
Resume profile
Job requirements
🧪 Testing

ResumeIntel AI uses Pytest for automated backend testing.

The test suite covers:

Resume upload API
PDF extraction
Resume profile extraction
Job description parsing
Skill matching
Experience matching
Match score calculation
Recommendation generation
Analysis API
Input validation
Error handling
Application logging
Configuration

Run the complete test suite:

python -m pytest -q

Latest full backend test result:

80 passed
1 warning

The warning is related to the current langchain-community FAISS integration dependency.

🛡️ Production Engineering

The backend includes production-oriented engineering practices.

Input Validation
Empty filename validation
Empty job description validation
File validation
Request validation
Pydantic schema validation
Error Handling

The API handles expected application errors using appropriate HTTP responses.

Examples include:

400 Bad Request
404 Not Found
422 Unprocessable Content
500 Internal Server Error

Unexpected application errors are handled through centralized error handling.

Logging

Application logging is configured using Python's logging infrastructure.

The logging layer supports:

INFO logs
ERROR logs
Application diagnostics
API execution visibility
Configuration

Configuration is centralized through:

app/config/settings.py

The application uses Pydantic Settings with environment-variable support.

Docker

The backend includes:

backend/Dockerfile
backend/.dockerignore

The Docker image has been successfully built and the FastAPI backend has been tested inside a container.

🐳 Docker

Build the backend image:

cd backend

docker build -t resumeintel-backend .

Run the container:

docker run --rm -p 8000:8000 --env-file .env resumeintel-backend

Then verify:

http://127.0.0.1:8000/api/v1/health

Docker is currently used as a deployment-ready backend configuration rather than as the primary local development workflow.

🌐 Deployment Status

ResumeIntel AI currently follows a local-first architecture for LLM inference.

Next.js Frontend
       │
       ▼
FastAPI Backend
       │
       ▼
LangChain / Agent Workflow
       │
       ├──────────────┐
       ▼              ▼
      RAG            MCP
       │              │
       ▼              ▼
     FAISS        MCP Tools
       │              │
       └───────┬──────┘
               ▼
             Ollama
               │
               ▼
            Qwen3 4B

The backend has been Dockerized and locally tested.

A Cloudflare Quick Tunnel can also be used temporarily to expose the local backend for development or demonstration purposes.

Permanent cloud deployment is intentionally not part of the current local-first setup, because the application currently relies on local Ollama inference.

📈 Project Status
Phase 1 — Foundation
 Project initialization
 Backend structure
 FastAPI foundation
 Health endpoint
 Configuration management
Phase 2 — Resume Intelligence
 PDF resume upload
 File validation
 PDF text extraction
 Resume profile extraction
 Skill normalization
 Experience extraction
Phase 3 — RAG & Retrieval
 Embedding generation
 Hugging Face embeddings
 FAISS vector store
 Semantic retrieval
 Resume context retrieval
 RAG integration
Phase 4 — Agentic AI
 Agent workflow
 Retrieval workflow
 Reasoning workflow
 Context processing
 Multi-stage analysis
Phase 5 — MCP
 MCP integration
 MCP tool integration
 Agent + MCP communication
Phase 6 — Job Intelligence
 Job description parsing
 Skill matching
 Missing skill detection
 Experience matching
 Match score calculation
 Recommendation generation
Phase 7 — Full Stack
 Next.js frontend
 Resume upload UI
 Job description input
 Analysis dashboard
 Match score visualization
 Agent activity display
 Loading states
 Error states
 Responsive UI
Phase 8 — Production Engineering
 Automated tests
 Input validation
 Error handling
 Application logging
 Production configuration
 Docker backend configuration
 Backend container build
 Backend container runtime test
 Permanent cloud backend deployment
 Permanent frontend deployment
 Permanent live demo
📊 Engineering Highlights

ResumeIntel AI demonstrates practical implementation of:

Python
   ↓
FastAPI
   ↓
LangChain
   ↓
LangGraph
   ↓
RAG
   ↓
Embeddings
   ↓
FAISS
   ↓
Semantic Retrieval
   ↓
Agentic Workflows
   ↓
MCP
   ↓
Tool Integration
   ↓
Ollama
   ↓
Qwen3
   ↓
Next.js
   ↓
REST APIs
   ↓
Automated Testing
   ↓
Docker
🎯 Learning & Engineering Goals

This project was built to demonstrate practical experience in:

Large Language Models
Generative AI
Retrieval-Augmented Generation
Embeddings
Vector databases
Semantic search
Agentic AI
LangChain
LangGraph
MCP
Tool integration
Local LLM inference
FastAPI
Next.js
API design
Automated testing
Error handling
Logging
Configuration management
Docker
🔮 Future Improvements

Potential future extensions include:

Advanced reranking
Hybrid search
Retrieval evaluation
RAG evaluation metrics
Authentication
Persistent database
Resume version comparison
Multiple job comparison
Advanced observability
Feedback-based retrieval improvement
Permanent cloud deployment
Production-scale LLM infrastructure

These features are intentionally outside the current project scope.

👨‍💻 Author
Avinash Singh

ResumeIntel AI was built as a practical GenAI / LLM Engineering project focused on:

RAG • Agentic AI • MCP • LLM Engineering • FastAPI • Next.js • Production Engineering

📄 License

This project is intended for educational and portfolio purposes.
