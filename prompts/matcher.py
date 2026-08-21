MATCHER_PROMPT = """
Compare candidate resume and job description.

Return:

1. Skill Match %
2. Experience Match %
3. Missing Skills
4. Candidate Strengths
5. Candidate Weaknesses

Resume:
{resume}

Job Description:
{jd}
"""