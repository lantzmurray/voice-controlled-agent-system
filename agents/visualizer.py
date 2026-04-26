"""
Visualizer - Renders timeline data as Streamlit UI components.

PURPOSE:
Takes the timeline data from timeline_builder.py and displays it
in a user-friendly way in the Streamlit interface.

This module provides multiple visualization formats:
1. render_timeline(): Full card view with all details
2. render_timeline_compact(): Collapsed expander for less screen space
3. get_timeline_summary(): One-line text summary
"""

import streamlit as st


def render_timeline(timeline: list):
    """
    Display timeline as a vertical sequence of styled cards.

    Each agent's contribution shows as a card with:
    - Step number
    - Timestamp
    - Agent name
    - Content preview (truncated to 300 chars)

    Args:
        timeline: List of timeline entries from build_timeline()
    """
    if not timeline:
        st.info("No timeline data available yet. Run a research query first.")
        return

    st.subheader("📅 Agent Execution Timeline")

    for i, entry in enumerate(timeline):
        with st.container():
            # Two-column layout: left for time/step, right for content
            col1, col2 = st.columns([1, 4])
            with col1:
                time_str = entry["timestamp"].split("T")[1][:8] if "T" in entry["timestamp"] else entry["timestamp"][-8:]
                st.text(f"Step {i+1}")
                st.caption(time_str)
            with col2:
                st.info(f"**{entry['agent']}**")
                # Truncate long content for display
                content = entry["content"]
                display = content[:300] + "..." if len(content) > 300 else content
                st.write(display)
            st.divider()


def render_timeline_compact(timeline: list):
    """
    Display timeline in a compact expandable section.

    Use this when you want the timeline hidden by default
    to save screen space.

    Args:
        timeline: List of timeline entries
    """
    if not timeline:
        return

    with st.expander("📅 View Timeline Details"):
        for i, entry in enumerate(timeline):
            st.markdown(f"**{i+1}. {entry['agent']}**")
            st.text(entry["timestamp"])
            content = entry["content"]
            display = content[:200] + "..." if len(content) > 200 else content
            st.write(display)
            st.divider()


def get_timeline_summary(timeline: list) -> str:
    """
    Get a brief one-line summary of the timeline.

    Example output: "5 steps across 4 agents: orchestrator, search_agent, summarize_agent, checker_agent"

    Args:
        timeline: List of timeline entries

    Returns:
        Human-readable summary string
    """
    if not timeline:
        return "No timeline data"

    agents = set(entry["agent"] for entry in timeline)
    return f"{len(timeline)} steps across {len(agents)} agents: {', '.join(agents)}"