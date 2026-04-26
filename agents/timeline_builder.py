"""
Timeline Builder - Constructs timeline from logged agent responses.

PURPOSE:
After the research pipeline completes, we have a bunch of logged entries
in TinyDB. This module retrieves them and builds an ordered timeline
for visualization.

The timeline shows the SEQUENCE of agent executions with their timestamps,
allowing users to see how long each agent took and in what order.
"""

from agents.base import get_topic_log, get_current_timestamp


def build_timeline(topic: str) -> list:
    """
    Build an ordered timeline from the logged agent responses.

    This retrieves all log entries for a topic from TinyDB and sorts
    them chronologically by timestamp.

    TIMELINE ENTRY STRUCTURE:
    {
        "agent": "search_agent",       # Which agent ran
        "content": "...",              # What it produced
        "timestamp": "2024-01-15T..."   # When it ran
    }

    Args:
        topic: The research topic to build timeline for

    Returns:
        List of timeline entries sorted by timestamp (oldest first)
    """
    log = get_topic_log(topic)
    timeline = []

    for entry in log:
        timeline.append({
            "agent": entry.get("agent", "unknown"),
            "content": entry.get("content", ""),
            "timestamp": entry.get("timestamp", get_current_timestamp())
        })

    # Sort by timestamp so entries appear in execution order
    return sorted(timeline, key=lambda x: x["timestamp"])


def get_timeline_stats(timeline: list) -> dict:
    """
    Calculate statistics from a completed timeline.

    Useful for showing summary info like:
    - How many steps total
    - Which agents were involved
    - Total execution duration

    Args:
        timeline: List of timeline entries

    Returns:
        Dictionary with statistics
    """
    if not timeline:
        return {"total_steps": 0, "agents": [], "duration": "0s"}

    # Collect unique agent names
    agents = set(entry["agent"] for entry in timeline)

    # Get first and last timestamps for duration calculation
    first_time = timeline[0]["timestamp"] if timeline else None
    last_time = timeline[-1]["timestamp"] if timeline else None

    return {
        "total_steps": len(timeline),
        "agents": list(agents),
        "first_timestamp": first_time,
        "last_timestamp": last_time
    }