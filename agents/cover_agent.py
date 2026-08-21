from agents.base import llm

from prompts.cover import COVER_PROMPT


def cover_agent(
    resume,
    jd,
):

    prompt = COVER_PROMPT.format(
        resume=resume,
        jd=jd,
    )

    return llm.invoke(prompt).text