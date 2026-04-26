"""
Search Agent - Collects raw information for a topic.

ROLE: First step in the research pipeline.
GOAL: Gather comprehensive background information on the topic.

This agent acts as a research assistant - it uses the LLM to generate
informative content based on its training knowledge. It doesn't search
the web (that's not implemented), but produces likely-relevant content.

INPUT: A research topic string
OUTPUT: A comprehensive informational response

Transcription Agent passes the transcription of audio to this agent.
Transcription = topic
"""

from agents.base import call_llm


def run_search(topic: str) -> str:
    """
    Search for information about the given topic.

    This prompts the LLM to act as a research assistant and provide
    comprehensive information about the topic, including key concepts,
    subtopics, facts, and trends.

    Args:
        topic: The research topic

    Returns:
        Search results as a formatted text string
    """
    prompt = f"""You are a research assistant. Provide comprehensive information about "{topic}".

Please include:
1. Key concepts and definitions
2. Main areas of focus or subtopics
3. Important facts, statistics, or findings
4. Current trends or recent developments

Be thorough and informative. Format your response clearly with headers."""
    return call_llm(prompt)