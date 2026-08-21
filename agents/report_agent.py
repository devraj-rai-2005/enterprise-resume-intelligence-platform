def generate_report(
    state,
):

    report = f"""
# Resume Intelligence Report

## Resume Analysis
{state['parsed_resume']}

---

## ATS Analysis
{state['ats_analysis']}

---

## Job Match
{state['job_match']}

---

## Resume Improvements
{state['resume_improvements']}

---

## Interview Questions
{state['interview_questions']}

---

## Cover Letter
{state['cover_letter']}
"""

    return report