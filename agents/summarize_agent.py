"""
Summarize Agent - Condenses information into key points.

ROLE: Second step in the research pipeline.
GOAL: Take raw information and distill it to essential points.

This agent condenses long-form content into 3-5 bullet points,
making it easier for users to quickly grasp the key findings.

INPUT: Raw text (from search agent)
OUTPUT: Condensed bullet-point summary
"""

from agents.base import call_llm


def summarize_results(text: str) -> str:
    """
    Summarize the given text into key points.

    The LLM is prompted to extract the most important information
    and present it as clear, concise bullet points.

    Args:
        text: The text to summarize

    Returns:
        A condensed summary in bullet point format
    """
    prompt = f"""Summarize the following information into 3-5 bullet points.

{text}

Rules:
- Use ONLY bullet points
- Each bullet must be 1-2 sentences max
- No paragraphs
- Focus on the most important insights

Output format:
- Point 1
- Point 2
- Point 3
"""

#summary = summarize_results(search_output)
#log_agent_response("summarizer", summary)
    return call_llm(prompt)