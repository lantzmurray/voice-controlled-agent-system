import pyaudio
import wave
import datetime

def record_audio(filename: str = None, duration: int = 5, rate: int = 16000, device_index: int = None) -> str:
    """
    Record audio from microphone for a fixed duration.

    Args:
        filename: Output file name (auto-generated if None)
        duration: Recording time in seconds
        rate: Sample rate (16000 recommended for speech/STT)

    Returns:
        Path to saved audio file
    """

    if filename is None:
        filename = f"audio_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"

    chunk = 1024  # frames per buffer (affects latency vs stability)
    channels = 1  # mono audio
    format = pyaudio.paInt16  # 16-bit audio

    # 16000 Hz captures up to ~8 kHz frequencies (sufficient for speech)

    p = pyaudio.PyAudio()

    if device_index is not None:
        mic_index = device_index
    else:
        mic_index = None
        for i in range(p.get_device_count()):
            info = p.get_device_info_by_index(i)
            if info['maxInputChannels'] > 0:
                print(f"Input device {i}: {info['name']}")
                if mic_index is None:
                    mic_index = i

        if mic_index is None:
            mic_index = 0

    print(f"🎤 Using device {mic_index}: {p.get_device_info_by_index(mic_index)['name']}")

    stream = p.open(
        format=format,
        channels=channels,
        rate=rate,
        input=True,
        input_device_index=mic_index,
        frames_per_buffer=chunk
    )

    frames = []

    for _ in range(0, int(rate / chunk * duration)):
        data = stream.read(chunk, exception_on_overflow=False)
        frames.append(data)

    print("✅ Done recording")

    # Cleanup
    stream.stop_stream()
    stream.close()
    p.terminate()

    # Save file
    with wave.open(filename, 'wb') as wf:
        wf.setnchannels(channels)
        wf.setsampwidth(p.get_sample_size(format))
        wf.setframerate(rate)
        wf.writeframes(b''.join(frames))

    return filename

   