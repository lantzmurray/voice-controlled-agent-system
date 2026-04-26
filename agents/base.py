"""
Base Agent - Shared utilities for timeline agents.

This module provides the foundation for all agents in the pipeline:
- LLM communication via Ollama (with streaming support for real-time feedback)
- TinyDB-based shared memory that persists agent responses with timestamps
- This allows us to track WHICH agent ran WHEN, building a timeline

KEY CONCEPT: TinyDB is a lightweight JSON database. Every agent's response
gets logged with a timestamp. Later, we can query this log to build a
timeline showing the execution order and timing of all agents.
"""

import requests
import json
from datetime import datetime
from tinydb import TinyDB, Query

# TinyDB database instance - stores all agent responses persistently
# File location: memory/memory_store.json
db = TinyDB("memory/memory_store.json")

# Query helper for searching the database by topic name
Topic = Query()
OLLAMA_TIMEOUT_SECONDS = 1800


def get_current_timestamp() -> str:
    """
    Get current UTC timestamp in ISO format.

    Returns:
        String like "2024-01-15T10:30:45.123456Z"
        The 'Z' suffix indicates UTC timezone.
    """
    return datetime.utcnow().isoformat() + "Z"


def call_llm(
    prompt: str,
    model: str = "llama2",
    timeout: int = OLLAMA_TIMEOUT_SECONDS,
) -> str:
    """
    Call LLaMA 2 model via Ollama API (non-streaming).

    This sends a prompt to the local Ollama server and waits for
    the COMPLETE response before returning. Good for shorter queries
    where you need the full result before proceeding.

    Args:
        prompt: The text prompt to send to the model
        model: Model name - "llama2" or "mistral" (default: llama2)
        timeout: Max seconds to wait for response (default: 600 = 10 min) 180 wasnt enough

    Returns:
        The model's complete response text
    """
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": True
        },
        timeout=(10, timeout),
        stream=True
    )
    response.raise_for_status()
    full_response = ""
    for line in response.iter_lines():
        if line:
            data = json.loads(line)
            full_response += data.get("response", "")
    return full_response.strip()


def call_llm_stream(
    prompt: str,
    model: str = "llama2",
    timeout: int = OLLAMA_TIMEOUT_SECONDS,
):
    """
    Call LLaMA model via Ollama with STREAMING response.

    This yields response chunks as they arrive from the model.
    The Ollama API sends JSON lines like:
        {"response": "Hello"}
        {"response": " World"}
        ...continues until done

    WHY STREAMING?
    - Ollama with llama2 is SLOW (~7+ minutes for long responses)
    - Without streaming: user sees NOTHING until complete (bad UX)
    - With streaming: user sees text appear character-by-character
    - Connection stays alive because data flows continuously

    Args:
        prompt: The text prompt to send
        model: Model name (default: llama2)
        timeout: Max seconds for the entire stream (default: 600 = 10 min)

    Yields:
        Text chunks (usually 1-20 characters at a time)
    """
    with requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": True  # Stream response chunks
        },
        stream=True,  # Don't buffer entire response
        timeout=(10, timeout)
    ) as response:
        response.raise_for_status()
        # Parse each line of the streaming response
        for line in response.iter_lines():
            if line:
                data = line.decode("utf-8")
                # Ollama sends JSON lines
                if data.startswith("{"):
                    import json
                    chunk = json.loads(data)
                    if "response" in chunk:
                        yield chunk["response"]


def log_agent_response(topic: str, agent: str, content: str):
    """
    Save an agent's response to TinyDB with a timestamp.

    This is the core logging function. Every agent calls this after
    completing its work. The log entry includes:
    - topic: Which research topic this was for
    - agent: Which agent produced this (e.g., "search_agent")
    - content: The actual response text
    - timestamp: When it was generated (for timeline ordering)

    TIMELINE LOG STRUCTURE:
    {
        "name": "AI trends in healthcare",
        "log": [
            {"agent": "search_agent", "content": "...", "timestamp": "..."},
            {"agent": "summarize_agent", "content": "...", "timestamp": "..."},
            ...
        ]
    }

    Args:
        topic: The research topic (used as the lookup key)
        agent: Name of the agent that generated the response
        content: The response content to store
    """
    timestamp = get_current_timestamp()

    # Check if this topic already exists in the database
    if db.contains(Topic.name == topic):
        # Append to existing topic's log
        db.update(
            lambda t: t["log"].append(
                {"agent": agent, "content": content, "timestamp": timestamp}
            ),
            Topic.name == topic
        )
    else:
        # Create new topic entry with first log entry
        db.insert({
            "name": topic,
            "log": [{"agent": agent, "content": content, "timestamp": timestamp}]
        })


def get_topic_log(topic: str):
    """
    Retrieve all logged entries for a specific topic.

    Args:
        topic: The research topic to look up

    Returns:
        List of log entries, each with 'agent', 'content', 'timestamp'
        Returns empty list if topic not found.
    """
    result = db.search(Topic.name == topic)
    return result[0]["log"] if result else []


def get_all_topics():
    """
    Get list of all topics that have been logged.

    Returns:
        List of topic name strings
    """
    return [item["name"] for item in db.all()]
