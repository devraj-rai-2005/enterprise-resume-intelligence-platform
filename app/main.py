import sys
import os

ROOT_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

sys.path.append(ROOT_DIR)


import tempfile
import streamlit as st

from graph.workflow import workflow
from utils.pdf_parser import extract_pdf
from utils.exporter import export_pdf


################################################
# PAGE CONFIG
################################################

st.set_page_config(
    page_title="Resume Intelligence Platform",
    layout="wide"
)


################################################
# TITLE
################################################

st.title(
    "🚀 Enterprise Resume Intelligence Platform"
)

st.markdown(
    "Multi-Agent Resume Analyzer powered by Gemini + LangGraph"
)


################################################
# SIDEBAR
################################################

st.sidebar.header(
    "Upload"
)

resume_file = st.sidebar.file_uploader(
    "Resume PDF",
    type=["pdf"]
)

job_description = st.sidebar.text_area(
    "Job Description",
    height=300
)

analyze = st.sidebar.button(
    "Analyze Resume"
)


################################################
# MAIN
################################################

if analyze:

    if resume_file is None:

        st.error(
            "Upload Resume"
        )

        st.stop()

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as tmp:

        tmp.write(
            resume_file.read()
        )

        resume_text = extract_pdf(
            tmp.name
        )

    with st.spinner(
        "Running Multi-Agent Workflow..."
    ):

        result = workflow.invoke(
            {
                "resume": resume_text,
                "jd": job_description
            }
        )

    ################################################
    # SCORE CARDS
    ################################################

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "ATS Score",
            "85%"
        )

    with col2:

        st.metric(
            "Job Match",
            "78%"
        )

    with col3:

        st.metric(
            "Agents",
            "7"
        )

    ################################################
    # TABS
    ################################################

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        [
            "Resume",
            "ATS",
            "Improve",
            "Interview",
            "Cover"
        ]
    )

    with tab1:

        st.markdown(
            result["parsed_resume"]
        )

    with tab2:

        st.markdown(
            result["ats_analysis"]
        )

        st.markdown(
            result["job_match"]
        )

    with tab3:

        st.markdown(
            result["resume_improvements"]
        )

    with tab4:

        st.markdown(
            result["interview_questions"]
        )

    with tab5:

        st.markdown(
            result["cover_letter"]
        )

    ################################################
    # PDF EXPORT
    ################################################

    pdf_path = export_pdf(
        result
    )

    with open(
        pdf_path,
        "rb"
    ) as file:

        st.download_button(
            "Download Report",
            file,
            "resume_report.pdf",
            "application/pdf"
        )