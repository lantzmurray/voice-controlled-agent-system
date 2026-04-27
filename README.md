# Project 15: Multi-Agent Research Pipeline with Audio I/O

A voice-powered research assistant that records audio input, transcribes it to text, runs it through a multi-agent pipeline (search → summarize → fact-check → report), and speaks the final report aloud. Perfect for hands-free research and accessibility.

## Screenshot

![VoiceControlledAgent](VoiceControlledAgent.png)

## Features

- **Voice Input**: Record 5-second audio clips for research queries
- **Speech Transcription**: Uses Whisper AI for accurate speech-to-text
- **Multi-Agent Pipeline**: Four specialized AI agents collaborate on research
- **Voice Output**: Text-to-speech playback of final reports
- **Timeline Tracking**: Logs all agent executions with timestamps
- **Local Processing**: All analysis runs locally using Ollama LLMs - no external API dependencies

## Architecture

### Core Agents

1. **Search Agent** (`agents/search_agent.py`)
   - Performs web searches for research topics
   - Collects relevant information

2. **Summarize Agent** (`agents/summarize_agent.py`)
   - Condenses search results into key points
   - Creates concise summaries

3. **Checker Agent** (`agents/checker_agent.py`)
   - Verifies facts in the summary
   - Identifies potential errors

4. **Report Agent** (`agents/report_agent.py`)
   - Generates polished final reports
   - Formats findings for presentation

5. **Timeline Builder Agent** (`agents/timeline_builder.py`)
   - Builds execution timelines
   - Tracks agent execution order and timing

6. **Visualizer Agent** (`agents/visualizer.py`)
   - Creates visual representations of data
   - Generates charts and graphs

### Audio Components

1. **Audio Input Agent** (`agents/audio.py`)
   - Records 5-second voice clips
   - Uses sounddevice + scipy for cross-platform recording

2. **Transcription Agent** (`agents/transcription.py`)
   - Transcribes audio to text using Whisper
   - Provides accurate speech-to-text conversion

3. **Speech Output Agent** (`agents/speech.py`)
   - Converts text to speech using pyttsx3
   - Provides audio feedback of results

4. **Memory Agent** (`agents/memory_agent.py`)
   - Manages persistent storage
   - Logs all interactions to TinyDB

### Supporting Components

- **Orchestrator** (`orchestrator.py`) - Coordinates agent workflows
- **Streamlit Frontend** (`frontend.py`) - User interface for voice interaction
- **TinyDB Memory** (`memory/memory_store.json`) - Persistent storage

## Installation

### Prerequisites

- Python 3.8 or higher
- Ollama installed and running (for local LLM inference)
- Microphone (for voice input)
- Speakers (for voice output)

### Setup Steps

1. **Navigate to the project directory**:
   ```bash
   cd SchoolOfAI/Official/soai-15-voice-controlled-agent
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Install and start Ollama** (if not already installed):
   ```bash
   # Install Ollama from https://ollama.com
   # Pull a model (llama2 is recommended)
   ollama pull llama2
   # Start Ollama service
   ollama serve
   ```

5. **Install Whisper** (for speech-to-text):
   ```bash
   # Whisper is installed via requirements.txt
   # First run will download the model automatically
   ```

## Running the Application

1. **Start the Streamlit application**:
   ```bash
   streamlit run frontend.py
   ```

2. **Open your browser**: Navigate to `http://localhost:8501`

3. **Grant microphone permissions** when prompted

## Usage

### 1. Record Voice Input

- Click the "Record" button to start a 5-second recording
- Speak your research query clearly
- The system will automatically transcribe your voice

### 2. Process Research

- Review the transcribed text
- Click "Research" to run the multi-agent pipeline
- Wait for all agents to complete

### 3. Review Results

- View the search results, summary, and final report
- Listen to the spoken report
- Check the timeline for agent execution details

## Workflow

```
Record Audio → Transcribe (Whisper) → Search → Summarize → Fact-Check → Report
     ↓               ↓                    ↓          ↓            ↓           ↓
  5-second      Convert speech      Find      Condense     Verify    Generate
  voice clip    to text           info      results       facts     polished
                                               ↓                        ↓
                                        Build Timeline & Visualize
                                               ↓
                                        Speak Results (pyttsx3)
```

## Configuration

### Environment Variables (Optional)

Create a `.env` file in the project root:

```env
OLLAMA_MODEL=llama2
OLLAMA_API_URL=http://localhost:11434/api/generate
```

### Ollama Models

The system supports any Ollama model. Recommended models:
- `llama2` - Good balance of speed and accuracy
- `mistral` - Faster inference
- `codellama` - Better for technical research

### Audio Settings

- **Recording Duration**: 5 seconds (configurable in `agents/audio.py`)
- **Sample Rate**: 44100 Hz
- **Channels**: Mono

## Project Structure

```
soai-15-voice-controlled-agent/
├── agents/
│   ├── __init__.py
│   ├── base.py                    # Shared LLM and memory utilities
│   ├── search_agent.py            # Performs web searches
│   ├── summarize_agent.py          # Condenses search results
│   ├── checker_agent.py           # Verifies facts
│   ├── report_agent.py            # Generates final reports
│   ├── timeline_builder.py        # Builds execution timelines
│   ├── visualizer.py             # Creates visualizations
│   ├── audio.py                 # Records voice input
│   ├── transcription.py           # Whisper speech-to-text
│   ├── speech.py                # pyttsx3 text-to-speech
│   └── memory_agent.py           # Manages persistent storage
├── memory/
│   └── memory_store.json         # TinyDB database (auto-created)
├── components.py                 # Reusable UI components
├── frontend.py                  # Streamlit UI
├── orchestrator.py               # Agent workflow coordination
├── test_mic.py                 # Microphone testing utility
├── requirements.txt              # Python dependencies
└── README.md                   # This file
```

## Dependencies

- `streamlit` - Web UI framework
- `whisper` - OpenAI's speech recognition model
- `sounddevice` - Audio recording
- `scipy` - Audio processing
- `pyttsx3` - Text-to-speech
- `tinydb` - Lightweight JSON database
- `requests` - HTTP client for Ollama API
- `numpy` - Numerical computing

## Troubleshooting

### Microphone Issues

If recording doesn't work:
1. Check microphone permissions in your browser
2. Verify your microphone is connected and working
3. Test with `python test_mic.py`
4. Check system audio settings

### Transcription Issues

If Whisper transcription fails:
1. Ensure Whisper model is downloaded (first run will download)
2. Check audio quality - speak clearly and close to microphone
3. Verify the audio file was created successfully
4. Check available disk space for model storage

### Ollama Connection Issues

If you see connection errors:
1. Verify Ollama is running: `ollama list`
2. Check the API URL: `curl http://localhost:11434/api/generate`
3. Ensure the model is pulled: `ollama pull llama2`

### Speech Output Issues

If text-to-speech doesn't work:
1. Check system audio settings
2. Verify speakers are connected and working
3. Test with a simple Python script:
   ```python
   import pyttsx3
   engine = pyttsx3.init()
   engine.say("Hello, this is a test")
   engine.runAndWait()
   ```

### Memory/Storage Issues

If you encounter database errors:
1. Delete the memory file: `rm memory/memory_store.json`
2. The application will recreate it on next run

### Slow Performance

For faster research:
1. Use a smaller model like `mistral`
2. Reduce the complexity of research queries
3. Increase Ollama's GPU resources if available
4. Use a smaller Whisper model (base vs large)

## Audio Stack

Built on **sounddevice + scipy** for cross-platform recording. The audio stack can be swapped with cloud services:

- **Eleven Labs** - High-quality text-to-speech
- **Google Cloud Speech-to-Text** - Cloud-based transcription
- **AWS Polly** - Amazon's text-to-speech service
- **Azure Speech Services** - Microsoft's speech platform

To use cloud services, modify the `agents/audio.py`, `agents/transcription.py`, and `agents/speech.py` files.

## Use Cases

- **Hands-Free Research**: Conduct research without typing
- **Accessibility**: Voice interface for users with mobility impairments
- **Quick Queries**: Fast research for on-the-go information
- **Learning Aid**: Educational tool for students
- **Meeting Notes**: Record and research meeting topics

## Important Notes

- First run will download the Whisper model (~150MB for base model)
- Audio recording requires microphone permissions
- All processing happens locally - no data is sent to external servers
- Speech recognition accuracy depends on audio quality and clarity
- Text-to-speech quality depends on system voice settings

## License

This project is part of the School of AI curriculum.
