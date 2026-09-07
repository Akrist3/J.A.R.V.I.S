# J.A.R.V.I.S — Voice Controlled AI Assistant

J.A.R.V.I.S is a Python-based voice assistant powered by OpenAI's GPT models, speech recognition, and offline text-to-speech synthesis (`pyttsx3`). It listend to voice commands, performs system tasks, launches websites, and engages in intelligent voice conversations.

---

## 🌟 Features

- **Voice Command Recognition**: Uses Google Speech Recognition API to interpret spoken input.
- **Offline Speech Synthesis**: Responds verbally using `pyttsx3`.
- **OpenAI GPT Integration**: Continuous voice chat powered by `gpt-3.5-turbo`.
- **AI Document Generation**: Generate and save detailed AI responses automatically into the `Openai/` folder using the trigger phrase *"using artificial intelligence"*.
- **System Control Shortcuts**:
  - Open system applications (Notepad, Calculator, Music folder).
  - Open popular web platforms (YouTube, Google, Wikipedia, GitHub, StackOverflow).
- **Time Reporting**: Speaks current time on demand.
- **Secure Configuration**: Uses `.env` files to keep API keys safe and unexposed.

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.8+**
- Active **OpenAI API Key**
- Microphone & Speakers

---

### Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/Akrist3/J.A.R.V.I.S.git
   cd J.A.R.V.I.S
   ```

2. **Create a Virtual Environment (Optional but Recommended)**
   ```bash
   python -m venv .venv
   # Activate on Windows:
   .venv\Scripts\activate
   # Activate on macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

   > **Windows Note on PyAudio**: If `pip install pyaudio` fails, run `pip install pipwin` followed by `pipwin install pyaudio`.

4. **Configure Environment Variables**
   - Copy `.env.example` to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Open `.env` and paste your OpenAI API key:
     ```env
     OPENAI_API_KEY=your_actual_openai_api_key_here
     ```

---

## 🎙️ Usage

Run the assistant script:

```bash
python main.py
```

### Voice Commands Examples

| Command / Keyword | Action |
| :--- | :--- |
| `"Open YouTube"`, `"Open Google"`, `"Open GitHub"` | Launches website in default browser |
| `"Open Notepad"`, `"Open Calculator"` | Launches local Windows application |
| `"Open Music"` | Opens default Music directory |
| `"The time"` | Speaks the current time |
| `"Using artificial intelligence <prompt>"` | Generates AI text document saved in `Openai/` |
| `"Reset chat"` | Resets chat history context |
| `"Jarvis quit"`, `"Exit"`, `"Goodbye"` | Terminates assistant process |
| *Any other query* | Sends query to OpenAI GPT and speaks the response |

---

## 📁 Repository Structure

```text
J.A.R.V.I.S/
├── main.py              # Application entry point and command processor
├── requirements.txt     # Python dependencies list
├── .env.example         # Template for environment configuration
├── .gitignore           # Git ignore rules for virtualenvs, keys & temp files
└── README.md            # Project documentation
```

---

## 🛡️ License & Contributing

Distributed under the MIT License. Contributions and feature suggestions are welcome via GitHub Pull Requests!
