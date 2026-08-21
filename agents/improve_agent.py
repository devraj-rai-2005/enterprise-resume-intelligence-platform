from agents.base import llm

from prompts.improve import IMPROVE_PROMPT


def improve_agent(
    resume,
    jd,
):

    prompt = IMPROVE_PROMPT.format(
        resume=resume,
        jd=jd,
    )

    return llm.invoke(prompt).text