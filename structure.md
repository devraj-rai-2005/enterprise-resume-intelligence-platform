
# FOLDER STRUCTURE

resume_ai_system/

├── app/
│   └── main.py
│
├── agents/
│   ├── resume_agent.py
│   ├── ats_agent.py
│   ├── job_match_agent.py
│   ├── improve_agent.py
│   ├── interview_agent.py
│   ├── cover_letter_agent.py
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
│   ├── interview.py
│   ├── resume.py
│   └── cover.py
│
├── utils/
│   ├── parser.py
│   ├── exporter.py
│   └── helper.py
│
├── output/
│
├── chroma_db/
│
├── requirements.txt
├── Dockerfile
├── .env
└── README.md
