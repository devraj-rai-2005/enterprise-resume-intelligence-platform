from langgraph.graph import (
    StateGraph,
    END
)

from graph.state import ResumeState

from utils.helper import create_id

from rag.vectordb import vectordb

from langchain_core.documents import Document


from agents.resume_parser import (
    parse_resume
)

from agents.ats_agent import (
    ats_agent
)

from agents.matcher_agent import (
    matcher_agent
)

from agents.improve_agent import (
    improve_agent
)

from agents.interview_agent import (
    interview_agent
)

from agents.cover_agent import (
    cover_agent
)

from agents.report_agent import (
    generate_report
)


#######################################################
# NODE 1
#######################################################

def store_resume_node(
    state: ResumeState,
):

    doc_id = create_id()

    document = Document(
        page_content=state["resume"],
        metadata={
            "id": doc_id
        }
    )

    vectordb.add_documents(
        [document]
    )

    state["embedding_id"] = doc_id

    return state


#######################################################
# NODE 2
#######################################################

def parser_node(
    state: ResumeState,
):

    state["parsed_resume"] = parse_resume(
        state["resume"]
    )

    return state


#######################################################
# NODE 3
#######################################################

def ats_node(
    state: ResumeState,
):

    state["ats_analysis"] = ats_agent(
        state["resume"],
        state["jd"]
    )

    return state


#######################################################
# NODE 4
#######################################################

def matcher_node(
    state: ResumeState,
):

    state["job_match"] = matcher_agent(
        state["resume"],
        state["jd"]
    )

    return state


#######################################################
# NODE 5
#######################################################

def improve_node(
    state: ResumeState,
):

    state["resume_improvements"] = improve_agent(
        state["resume"],
        state["jd"]
    )

    return state


#######################################################
# NODE 6
#######################################################

def interview_node(
    state: ResumeState,
):

    state["interview_questions"] = interview_agent(
        state["resume"],
        state["jd"]
    )

    return state


#######################################################
# NODE 7
#######################################################

def cover_node(
    state: ResumeState,
):

    state["cover_letter"] = cover_agent(
        state["resume"],
        state["jd"]
    )

    return state


#######################################################
# NODE 8
#######################################################

def report_node(
    state: ResumeState,
):

    state["final_report"] = generate_report(
        state
    )

    return state


#######################################################
# BUILD GRAPH
#######################################################

builder = StateGraph(
    ResumeState
)


#######################################################
# ADD NODES
#######################################################

builder.add_node(
    "store_resume",
    store_resume_node
)

builder.add_node(
    "resume_parser",
    parser_node
)

builder.add_node(
    "ats",
    ats_node
)

builder.add_node(
    "matcher",
    matcher_node
)

builder.add_node(
    "improve",
    improve_node
)

builder.add_node(
    "interview",
    interview_node
)

builder.add_node(
    "cover",
    cover_node
)

builder.add_node(
    "report",
    report_node
)


#######################################################
# ENTRY
#######################################################

builder.set_entry_point(
    "store_resume"
)


#######################################################
# EDGES
#######################################################

builder.add_edge(
    "store_resume",
    "resume_parser"
)

builder.add_edge(
    "resume_parser",
    "ats"
)

builder.add_edge(
    "ats",
    "matcher"
)

builder.add_edge(
    "matcher",
    "improve"
)

builder.add_edge(
    "improve",
    "interview"
)

builder.add_edge(
    "interview",
    "cover"
)

builder.add_edge(
    "cover",
    "report"
)

builder.add_edge(
    "report",
    END
)


#######################################################
# COMPILE
#######################################################

workflow = builder.compile()