"""
Report Agent - Generates the final polished research report.

ROLE: Final step in the research pipeline.
GOAL: Produce a professional, structured final deliverable.

This agent takes the summary and fact-checker feedback to create
a polished research report with executive summary, key findings,
considerations, and conclusion.

INPUT: Summary + Corrections (from summarize and checker agents)
OUTPUT: Final formatted research report
"""
from agents.base import call_llm


def generate_report(summary: str, corrections: str) -> str:
    """
    Generate a polished final report.

    Args:
        summary: The summarized content
        corrections: Critical review feedback

    Returns:
        A formatted research report
    """
    prompt = f"""Using the summary and review feedback below, write a polished research report.

Instructions:
- Use the summary as the main source content
- Use the review feedback to refine, qualify, or soften weak claims
- Do not invent new facts
- If a claim appears uncertain or unverifiable, present it cautiously
- Keep the tone professional and clear

The report should include:
1. Executive Summary (2-3 sentences)
2. Key Findings (bullet points)
3. Considerations & Recommendations
4. Conclusion

Summary:
{summary}

Review Feedback:
{corrections}
"""
    return call_llm(prompt)