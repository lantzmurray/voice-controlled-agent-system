import streamlit as st
import pyaudio
import threading
import os
import sys

PACKAGE_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if PACKAGE_ROOT not in sys.path:
    sys.path.insert(0, PACKAGE_ROOT)

from orchestrator import run_research_pipeline
from agents.audio import record_audio
from agents.transcription import transcribe_audio
from agents.speech import speak_report
from agents.base import get_current_timestamp
from components import render_app_footer, run_with_status_updates

p = pyaudio.PyAudio()



st.title("Multi-Agent Research Assistant with Voice")

if "audio_file" not in st.session_state:
    st.session_state.audio_file = None

if "transcript" not in st.session_state:
    st.session_state.transcript = ""

if "report" not in st.session_state:
    st.session_state.report = ""

st.write("Record your voice, transcribe it, then generate a report.")

#new audio dropdown to select audio input device
audio_devices = []
for i in range(p.get_device_count()):
    info = p.get_device_info_by_index(i)
    if info['maxInputChannels'] > 0:
        audio_devices.append((i, info['name']))

audio_device_index = st.selectbox(
    "Select Audio Device",
    [d[0] for d in audio_devices],
    format_func=lambda x: [d[1] for d in audio_devices if d[0] == x][0]
)

if st.button("Record Audio"):
    def record_and_transcribe():
        """Capture audio first, then transcribe it while the UI stays alive."""
        audio_file = record_audio(duration=5, device_index=audio_device_index)
        return audio_file, transcribe_audio(audio_file)

    st.session_state.audio_file, st.session_state.transcript = run_with_status_updates(
        record_and_transcribe,
        start_message="Recording and transcribing audio..."
    )

    st.success("Recording complete.")
    st.write("Transcript:")
    st.write(st.session_state.transcript)

if st.button("Generate Report"):
    if not st.session_state.transcript:
        st.warning("Please record audio first.")
    else:
        transcript = st.session_state.transcript
        result = run_with_status_updates(
            lambda: run_research_pipeline(transcript),
            start_message="Generating the voice research report..."
        )
        st.session_state.report = result["report"]

        st.success("Report generated.")
        st.subheader("Report")
        st.write(st.session_state.report)

if st.button("Replay Report"):
    if not st.session_state.report:
        st.warning("No report available yet.")
    else:
        threading.Thread(target=speak_report, args=(st.session_state.report,)).start()
        #Threading needed to UI isn't reset upon clicking button 


render_app_footer()
