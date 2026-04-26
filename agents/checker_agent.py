"""
Checker Agent - Reviews content for accuracy and bias.

ROLE: Third step in the research pipeline.
GOAL: Identify potential issues before final report.

This agent acts as a critical reviewer - checking for exaggerated claims,
unbalanced perspectives, missing context, and suggesting improvements.

INPUT: Summary text (from summarize agent)
OUTPUT: Critical feedback and suggestions
"""

from agents.base import call_llm


def fact_check(text: str) -> str:
    """
    Review the text for accuracy, bias, and gaps.

    Args:
        text: The summary text to review

    Returns:
        Structured feedback on the content
    """
    prompt = f"""Review the following summary for possible accuracy issues, bias, and missing context.

Instructions:
- Be critical but constructive
- Do not invent facts
- If something cannot be verified from the summary alone, say so
- Keep feedback concise and specific

Provide output under these headings:
1. Potentially Unverifiable or Weak Claims
2. Possible Bias or Imbalance
3. Missing Context
4. Improvement Suggestions

Summary to review:
{text}
"""
    return call_llm(prompt)