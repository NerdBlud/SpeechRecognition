# NERDBLUD Global Speech Recognition

<pre align="center">
<font color="#FFD700">
                     ▄▄ ▄▄    ▄▄          ▄▄ 
                     ██ ██    ██          ██ 
████▄ ▄█▀█▄ ████▄ ▄████ ████▄ ██ ██ ██ ▄████ 
██ ██ ██▄█▀ ██ ▀▀ ██ ██ ██ ██ ██ ██ ██ ██ ██ 
██ ██ ▀█▄▄▄ ██    ▀████ ████▀ ██ ▀██▀█ ▀████ 
</font>
</pre>

A high-performance, multilingual command-line tool for speech-to-text transcription. Powered by OpenAI's Whisper (Turbo), this tool offers near-human accuracy across 99+ languages with a sleek, interactive terminal interface.

---

## Features

* **Multilingual Support**: Auto-detects and transcribes 99+ languages.
* **Modern Engine**: Built on Whisper "Turbo" for the best speed-to-accuracy ratio.
* **Interactive CLI**: Beautiful terminal UI with real-time status spinners and panels.
* **Toggle Recording**: Start and stop recording manually with a single keystroke.
* **Python 3.13 Optimized**: Custom-built to handle the latest Python module removals (aifc/audioop).

---

## Requirements

* **Python 3.13** or higher
* **FFmpeg**: Required for audio processing
  * *Windows*: `choco install ffmpeg`
  * *Linux*: `sudo apt install ffmpeg`
  * *Mac*: `brew install ffmpeg`

---

## Installation

```bash
# Clone the repository
git clone https://github.com/NerdBlud/SpeechRecognition.git
cd SpeechRecognition

# Install dependencies
pip install -r requirements.txt

```

---

## Usage

Run the interface:

```bash
python main.py

```

### Interactive Controls:

1. **Initialize**: Wait for the **Nerdblud** engine to load the neural model.
2. **Start**: Press `ENTER` to begin listening.
3. **Speak**: The system captures all audio from your default microphone.
4. **Stop**: Press `ENTER` again to trigger the transcription engine.
5. **Exit**: Press `CTRL+C` at any time to shut down the system.

---

## Troubleshooting

If you encounter a `ModuleNotFoundError` regarding `aifc`, ensure you are using the provided `main.py` which implements the 3.13 compatibility layer, or install the backport:

```bash
pip install aifc

```

---

## License

MIT License - Created by **Nerdblud**