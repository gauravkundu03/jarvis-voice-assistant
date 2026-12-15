# Jarvis - Python Voice Assistant

A voice-controlled assistant that listens for the wake word **"Jarvis"**, takes a spoken command, and either runs a built-in action (open websites, play songs, read news) or sends the question to Google Gemini and speaks the answer.

## Features

- Wake word detection ("Jarvis")
- Speech to text (Google Speech Recognition)
- Text to speech (pyttsx3)
- Open YouTube, Google, GitHub, Superset
- Play songs from a custom music library
- Read top news headlines (NewsAPI)
- Answer general questions with Gemini AI

## Tech Stack

| Purpose | Tool |
|---|---|
| Speech to text | `SpeechRecognition` + Google Web Speech |
| Text to speech | `pyttsx3` |
| News | NewsAPI |
| AI answers | Google Gemini API |
| HTTP | `requests` |
| Browser control | `webbrowser` |

## Workflow

### 1. Overall flow

```mermaid
flowchart TD
    A([Start main.py]) --> B["Speak: Initializing Jarvis"]
    B --> C["Listen on microphone"]
    C --> D{"Heard the word Jarvis?"}
    D -- No --> Z([Exit])
    D -- Yes --> E["Speak: Yes, how can I help you?"]
    E --> F["Listen for command"]
    F --> G["Speech to text (Google)"]
    G --> H["processedcommand(command)"]
    H --> I{"Match command"}
    I -- "open youtube / google / github / superset" --> J["Open website in browser"]
    I -- "play song" --> K["Look up song in musiclibrary"]
    I -- "news" --> L["Fetch headlines from NewsAPI"]
    I -- "anything else" --> M["Send to Gemini API"]
    K --> K1{"Song found?"}
    K1 -- Yes --> K2["Open song link"]
    K1 -- No --> K3["Speak: couldn't find song"]
    L --> L1["Speak top 5 headlines"]
    M --> M1["Speak AI answer"]
    J --> Z
    K2 --> Z
    K3 --> Z
    L1 --> Z
    M1 --> Z
```

### 2. Component interaction

```mermaid
sequenceDiagram
    actor User
    participant Mic as Microphone
    participant SR as SpeechRecognition
    participant Main as main.py
    participant News as NewsAPI
    participant AI as Gemini API
    participant TTS as pyttsx3

    User->>Mic: "Jarvis"
    Mic->>SR: audio
    SR->>Main: "jarvis"
    Main->>TTS: "Yes, how can I help you?"
    User->>Mic: command
    Mic->>SR: audio
    SR->>Main: command text
    alt news
        Main->>News: GET top-headlines
        News-->>Main: articles JSON
        Main->>TTS: read headlines
    else general question
        Main->>AI: POST generateContent
        AI-->>Main: answer text
        Main->>TTS: speak answer
    end
    TTS-->>User: voice output
```

## Project Structure

```
jarvis/
├── main.py              # Main program: listen, process, respond
├── musiclibrary.py      # Dictionary of song names and links
├── client.py            # API keys (NOT committed, listed in .gitignore)
├── client_example.py    # Template for client.py
├── .gitignore
└── README.md
```

## Setup

**1. Clone and enter the project**
```
git clone https://github.com/YOUR_USERNAME/jarvis.git
cd jarvis
```

**2. Create and activate a virtual environment (Windows)**
```
python -m venv .venv
.venv\Scripts\activate
```

**3. Install dependencies**
```
pip install SpeechRecognition pyttsx3 requests pyaudio
```

**4. Create `client.py`** (copy from `client_example.py`)
```python
NEWS_API_KEY = "your_news_key"
GEMINI_API_KEY = "your_google_key"
```

Get the keys from:
- NewsAPI: https://newsapi.org
- Gemini: https://aistudio.google.com

**5. Add songs in `musiclibrary.py`**
```python
music = {
    "songname": "https://www.youtube.com/watch?v=...",
}
```
Song keys are lowercase with no spaces (for example, saying "play shape of you" looks up `shapeofyou`).

**6. Run**
```
python main.py
```

## Usage

1. Run the program and wait for "Listening...".
2. Say **"Jarvis"**.
3. After "Yes, how can I help you?", say a command.

| Say | Result |
|---|---|
| "open youtube" | Opens YouTube |
| "open google" | Opens Google |
| "open github" | Opens GitHub |
| "play shape of you" | Opens the matching song link |
| "news" | Reads top 5 headlines |
| "what is the capital of India" | Gemini answers by voice |

## Security

- Never commit `client.py`. It is excluded by `.gitignore`.
- If a key is ever exposed, delete it and generate a new one.

## Future Improvements

- Run in a continuous loop instead of once per launch
- Add weather, reminders and system controls
- Offline wake-word detection
- Conversation memory for follow-up questions
