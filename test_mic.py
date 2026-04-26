import pyaudio

p = pyaudio.PyAudio()

print("Available audio devices:\n")
for i in range(p.get_device_count()):
    info = p.get_device_info_by_index(i)
    channels = info['maxInputChannels']
    if channels > 0:
        print(f"  {i}: {info['name']} (inputs: {channels})")

print("\nSelect a device by index and test recording with:")
print("  from agents.audio import record_audio")
print("  record_audio()")
p.terminate()