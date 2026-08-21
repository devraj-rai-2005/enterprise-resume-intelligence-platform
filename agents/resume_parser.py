from agents.base import llm


def parse_resume(resume):

    prompt = f"""
    Extract:

    - Summary
    - Skills
    - Education
    - Experience
    - Projects
    - Certifications

    Resume:

    {resume}
    """

    return llm.invoke(prompt).text