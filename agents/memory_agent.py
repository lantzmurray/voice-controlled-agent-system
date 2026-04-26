"""
Memory Agent - Provides persistent memory for research topics.

This agent uses TinyDB to store and retrieve conversation history
for each research topic, enabling context continuity across sessions.
"""

import requests
import json
from tinydb import TinyDB, Query

db = TinyDB("memory/memory_store.json")
Topic = Query()
OLLAMA_TIMEOUT_SECONDS = 1800

OLLAMA_API_URL = "http://localhost:11434/api/generate"


def _read_ollama_stream(response: requests.Response) -> str:
    """Read Ollama's streamed NDJSON chunks into one response string."""
    chunks = []
    for line in response.iter_lines(decode_unicode=True):
        if not line:
            continue
        data = json.loads(line)
        chunks.append(data.get("response", ""))
        if data.get("done"):
            break
    return "".join(chunks).strip()


def call_llama(prompt: str) -> str:
    """
    Call LLaMA 2 model via Ollama API.

    Args:
        prompt: The prompt to send to the model

    Returns:
        The model's response text
    """
    with requests.post(
        OLLAMA_API_URL,
        json={
            "model": "llama2",
            "prompt": prompt,
            "stream": True,
        },
        timeout=(10, OLLAMA_TIMEOUT_SECONDS),
        stream=True,
    ) as response:
        response.raise_for_status()
        return _read_ollama_stream(response)


def get_topic_history(topic: str):
    """
    Retrieve conversation history for a specific topic.

    Args:
        topic: The research topic to look up

    Returns:
        List of message dictionaries with 'user' and 'ai' keys
    """
    result = db.search(Topic.name == topic)
    return result[0]["messages"] if result else []


def update_memory(topic: str, user_msg: str, ai_msg: str):
    """
    Append a new exchange to the topic's memory.

    Args:
        topic: The research topic
        user_msg: The user's input message
        ai_msg: The AI's response message
    """
    if db.contains(Topic.name == topic):
        db.update(
            lambda t: t["messages"].append({"user": user_msg, "ai": ai_msg}),
            Topic.name == topic
        )
    else:
        db.insert({
            "name": topic,
            "messages": [{"user": user_msg, "ai": ai_msg}]
        })


def run_agent(topic: str, user_input: str) -> str:
    """
    Run the memory agent with a user query.

    Retrieves existing memory for the topic, builds context,
    queries LLaMA, and updates memory with the exchange.

    Args:
        topic: The research topic
        user_input: The user's question or note

    Returns:
        The AI's response
    """
    history = get_topic_history(topic)
    memory_context = "\n".join(
        [f"User: {m['user']}\nAI: {m['ai']}" for m in history]
    )

    prompt = f"{memory_context}\nUser: {user_input}\nAI:"
    ai_reply = call_llama(prompt)
    update_memory(topic, user_input, ai_reply)
    return ai_reply
