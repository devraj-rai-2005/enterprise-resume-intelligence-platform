from typing import TypedDict


class ResumeState(TypedDict):

    # Input
    resume: str
    jd: str

    # RAG
    embedding_id: str

    # Agents Output
    parsed_resume: str

    ats_analysis: str

    job_match: str

    resume_improvements: str

    interview_questions: str

    cover_letter: str

    final_report: str