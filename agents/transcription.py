"""
Transcription Agent built from Project 5
"""

import whisper
import numpy as np
import scipy.io.wavfile as wavfile

model = whisper.load_model("base")

def transcribe_audio(filename: str) -> str:
    """
    Transcribe a local audio file to text using Whisper.

    Args:
        filename: Path to the local audio file

    Returns:
        Transcribed text
    """
    rate, audio_data = wavfile.read(filename)
    audio = audio_data.astype(np.float32) / 32768.0
    if audio.ndim > 1:
        audio = audio.mean(axis=1)
    result = model.transcribe(audio)
    return result["text"].strip()