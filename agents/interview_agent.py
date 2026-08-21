from agents.base import llm

from prompts.interview import INTERVIEW_PROMPT


def interview_agent(
    resume,
    jd,
):

    prompt = INTERVIEW_PROMPT.format(
        resume=resume,
        jd=jd,
    )

    return llm.invoke(prompt).text