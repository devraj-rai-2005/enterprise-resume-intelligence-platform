from agents.base import llm

from prompts.ats import ATS_PROMPT


def ats_agent(
    resume,
    jd,
):

    prompt = ATS_PROMPT.format(
        resume=resume,
        jd=jd,
    )

    return llm.invoke(prompt).text