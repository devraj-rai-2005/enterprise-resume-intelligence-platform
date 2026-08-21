ATS_PROMPT = """
You are an ATS expert.

Analyze the resume against the job description.

Return:

1. ATS Score out of 100
2. Missing Skills
3. Missing Technologies
4. Missing Keywords
5. Resume Weaknesses
6. ATS Optimization Suggestions

Resume:
{resume}

Job Description:
{jd}
"""