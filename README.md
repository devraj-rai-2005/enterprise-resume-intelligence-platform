# 🚀 Enterprise Resume Intelligence Platform

> **An AI-powered multi-agent system that analyzes resumes, evaluates ATS compatibility, matches candidates against job descriptions, improves resumes, generates interview preparation material, and creates personalized cover letters.**

Built with **LangGraph, LangChain, Gemini, RAG, ChromaDB, and Streamlit**.

---

## 🧠 What Is This?

The **Enterprise Resume Intelligence Platform** is a multi-agent GenAI application designed to turn a static resume into an intelligent career analysis system.

Instead of using one LLM prompt for everything, the system uses specialized AI agents orchestrated through **LangGraph**.

Given a resume and a target job description, the system can:

* Parse and understand the resume
* Analyze ATS compatibility
* Identify missing skills and keywords
* Calculate job-fit insights
* Recommend resume improvements
* Generate personalized interview questions
* Create a tailored cover letter
* Store resume information using vector embeddings
* Generate a downloadable PDF report

---

## ✨ Key Features

### 📄 Resume Intelligence

Extracts and analyzes:

* Professional summary
* Technical skills
* Education
* Experience
* Projects
* Certifications

### 🎯 ATS Analysis

Evaluates the resume against a target job description and identifies:

* ATS compatibility
* Missing keywords
* Missing technologies
* Skill gaps
* Resume weaknesses
* Optimization opportunities

### 🔎 Job Matching

Analyzes the relationship between the candidate and the target position:

* Skill match
* Experience match
* Strengths
* Weaknesses
* Missing skills

### ✍️ Resume Optimization

The improvement agent generates recommendations and rewrites important resume sections based on the target role.

### 🎤 Interview Preparation

Generates role-specific:

* HR questions
* Technical questions
* Project questions
* Behavioral questions

### 💼 Personalized Cover Letter

Creates a cover letter based on both the candidate's resume and the target job description.

### 🧠 RAG + Vector Database

Resume information can be embedded and stored in **ChromaDB**, enabling semantic retrieval and creating the foundation for context-aware resume intelligence.

### 📊 Enterprise Dashboard

A Streamlit interface provides:

* Resume upload
* Job description input
* AI analysis
* Agent results
* ATS insights
* Interview preparation
* Cover letter
* PDF report download

---

# 🏗️ System Architecture

```text
                         ┌──────────────────────┐
                         │        USER          │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │   Streamlit UI       │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │    LangGraph         │
                         │  Workflow Engine     │
                         └──────────┬───────────┘
                                    │
              ┌─────────────────────┼─────────────────────┐
              │                     │                     │
              ▼                     ▼                     ▼
       Resume Parser          ATS Agent            Job Match Agent
              │                     │                     │
              └─────────────────────┼─────────────────────┘
                                    │
              ┌─────────────────────┼─────────────────────┐
              │                     │                     │
              ▼                     ▼                     ▼
       Improve Agent         Interview Agent       Cover Agent
              │                     │                     │
              └─────────────────────┼─────────────────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │    RAG Layer         │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │ Gemini Embeddings    │
                         │      + ChromaDB      │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │   Report Generator   │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │    PDF Report        │
                         └──────────────────────┘
```

---

# 🔄 Workflow

```text
Resume PDF
    │
    ▼
PDF Text Extraction
    │
    ▼
Resume Storage / Embedding
    │
    ▼
Resume Parser Agent
    │
    ▼
ATS Analysis Agent
    │
    ▼
Job Matching Agent
    │
    ▼
Resume Improvement Agent
    │
    ▼
Interview Agent
    │
    ▼
Cover Letter Agent
    │
    ▼
Report Generator
    │
    ▼
Downloadable PDF
```

---

# 🤖 Multi-Agent Architecture

| Agent                    | Responsibility                                |
| ------------------------ | --------------------------------------------- |
| Resume Parser            | Understands and structures resume information |
| ATS Agent                | Evaluates ATS compatibility                   |
| Job Match Agent          | Analyzes candidate-job fit                    |
| Resume Improvement Agent | Optimizes resume content                      |
| Interview Agent          | Generates personalized interview preparation  |
| Cover Letter Agent       | Creates tailored cover letters                |
| Report Agent             | Combines the analysis into a final report     |

The agents are orchestrated using **LangGraph**, allowing the workflow to be represented as an explicit stateful graph rather than a collection of independent LLM calls.

---

# 🛠️ Tech Stack

### AI / LLM

* **Google Gemini**
* **LangChain**
* **LangGraph**

### RAG

* **Gemini Embeddings**
* **ChromaDB**
* Semantic retrieval

### Backend

* Python
* Pydantic
* PyMuPDF

### Frontend

* Streamlit

### Document Generation

* ReportLab

### Deployment

* Docker

---

# 📂 Project Structure

```text
enterprise-resume-intelligence/
│
├── app/
│   └── main.py
│
├── agents/
│   ├── base.py
│   ├── resume_parser.py
│   ├── ats_agent.py
│   ├── matcher_agent.py
│   ├── improve_agent.py
│   ├── interview_agent.py
│   ├── cover_agent.py
│   └── report_agent.py
│
├── graph/
│   ├── state.py
│   └── workflow.py
│
├── rag/
│   ├── embeddings.py
│   ├── vectordb.py
│   └── retriever.py
│
├── prompts/
│   ├── ats.py
│   ├── matcher.py
│   ├── improve.py
│   ├── interview.py
│   └── cover.py
│
├── utils/
│   ├── pdf_parser.py
│   ├── exporter.py
│   └── helper.py
│
├── config/
│   └── settings.py
│
├── chroma_db/
├── output/
│
├── .env.example
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/enterprise-resume-intelligence.git

cd enterprise-resume-intelligence
```

## 2. Create a virtual environment

### Conda

```bash
conda create -n resume-ai python=3.12
conda activate resume-ai
```

### Or venv

```bash
python -m venv .venv
```

Activate it:

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Gemini API

Create a `.env` file:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

> Never commit your `.env` file to GitHub.

---

# ▶️ Run the Application

```bash
streamlit run app/main.py
```

The application will open in your browser.

---

# 🐳 Run with Docker

Build the image:

```bash
docker build -t enterprise-resume-intelligence .
```

Run:

```bash
docker run -p 8501:8501 --env-file .env enterprise-resume-intelligence
```

Then open:

```text
http://localhost:8501
```

---

# 📊 Example Workflow

### Step 1 — Upload Resume

Upload a PDF resume through the Streamlit dashboard.

### Step 2 — Add Job Description

Paste the target job description.

### Step 3 — Run Analysis

The LangGraph workflow executes the specialized agents.

### Step 4 — Review Results

The dashboard provides:

```text
Resume Analysis
       ↓
ATS Analysis
       ↓
Job Match
       ↓
Resume Improvements
       ↓
Interview Preparation
       ↓
Cover Letter
```

### Step 5 — Export

Download the complete analysis as a PDF report.

---

# 🧩 Engineering Concepts Demonstrated

This project demonstrates practical implementation of:

* Multi-agent AI systems
* Stateful agent orchestration
* LangGraph workflows
* LLM application architecture
* Retrieval-Augmented Generation
* Vector databases
* Semantic embeddings
* Prompt engineering
* Resume information extraction
* ATS optimization
* Document processing
* AI-powered personalization
* Streamlit application development
* PDF generation
* Dockerized deployment

---

# 🔐 Environment Variables

| Variable         | Description           |
| ---------------- | --------------------- |
| `GOOGLE_API_KEY` | Google Gemini API key |

---

# 🚧 Future Improvements

The architecture is designed to be extended with:

* [ ] MCP-based integrations
* [ ] Real-time job-board search
* [ ] Advanced resume scoring
* [ ] Structured Pydantic agent outputs
* [ ] Human-in-the-loop review
* [ ] Agent memory
* [ ] Candidate profile persistence
* [ ] Authentication
* [ ] PostgreSQL
* [ ] Production observability
* [ ] LangSmith tracing
* [ ] Cloud deployment

---

# 🎯 Why This Project?

Traditional resume tools usually provide a single score or generic suggestions.

This project explores a different approach:

> **Use specialized AI agents and an orchestrated workflow to create an end-to-end resume intelligence system.**

The goal was not simply to build another chatbot, but to design an AI system with modular agents, state management, retrieval, and a production-oriented application architecture.

---

# 👨‍💻 Author

**DEV**

AI Engineer | Generative AI | LangChain | LangGraph | RAG | Multi-Agent Systems

---
