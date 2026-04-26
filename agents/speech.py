import pyttsx3
import datetime


def speak_report(text: str):
    """
    Convert text to speech and play it aloud.

    Args:
        text: The report text to speak
    """
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()