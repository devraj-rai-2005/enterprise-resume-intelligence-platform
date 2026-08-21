from agents.base import llm

from prompts.matcher import MATCHER_PROMPT


def matcher_agent(
    resume,
    jd,
):

    prompt = MATCHER_PROMPT.format(
        resume=resume,
        jd=jd,
    )

    return llm.invoke(prompt).text