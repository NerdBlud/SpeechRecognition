import logging
import queue
import sys
import numpy as np
import sounddevice as sd
import whisper
from rich.console import Console
from rich.panel import Panel
from rich.live import Live
from rich.spinner import Spinner

logging.basicConfig(level=logging.ERROR)
console = Console()

BRANDING_ASCII = r"""
                      ▄▄ ▄▄    ▄▄          ▄▄ 
                      ██ ██    ██          ██ 
████▄ ▄█▀█▄ ████▄ ▄████ ████▄ ██ ██ ██ ▄████ 
██ ██ ██▄█▀ ██ ▀▀ ██ ██ ██ ██ ██ ██ ██ ██ ██ 
██ ██ ▀█▄▄▄ ██    ▀████ ████▀ ██ ▀██▀█ ▀████ 
"""

class GlobalTranscriber:

    def __init__(self, model_size: str = "turbo"):
        self.sample_rate = 16000
        self.audio_queue = queue.Queue()
        self.recording = False
        
        console.print(f"[bold cyan]{BRANDING_ASCII}[/bold cyan]")
        
        with console.status(f"[bold yellow]Loading Neural Engine ({model_size})...", spinner="dots"):
            self.model = whisper.load_model(model_size)
        
        console.clear()

    def _audio_callback(self, indata, frames, time, status):
        if self.recording:
            self.audio_queue.put(indata.copy())

    def run(self):
        """Primary application loop."""
        console.print(f"[bold cyan]{BRANDING_ASCII}[/bold cyan]")
        console.print(Panel.fit(
            " [bold white]GLOBAL SPEECH INTERFACE[/bold white] \n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            " • [bold green]ENTER[/bold green] : Start Recording\n"
            " • [bold red]ENTER[/bold red] : Stop & Transcribe\n"
            " • [bold yellow]CTRL+C[/bold yellow]: Exit Application",
            border_style="cyan",
            padding=(1, 2)
        ))

        while True:
            try:
                # Idle state
                sys.stdin.read(1) 
                
                self.recording = True
                audio_buffer = []
                
                with sd.InputStream(samplerate=self.sample_rate, channels=1, callback=self._audio_callback):
                    with Live(Spinner("bouncingBall", text="[bold red] LISTENING..."), transient=True):
                        input() 
                        self.recording = False
                
                self._process_recording()
                console.print("\n[dim]Ready for next input...[/dim]")
                
            except KeyboardInterrupt:
                console.print("\n[bold red]Shutting down system...[/bold red]")
                break

    def _process_recording(self):
        with console.status("[bold magenta]Decoding and identifying language...", spinner="arc"):
            data_list = []
            while not self.audio_queue.empty():
                data_list.append(self.audio_queue.get())
            
            if not data_list:
                console.print("[red]System error: No audio data found.[/red]")
                return

            # Combine chunks and convert to float32
            audio_np = np.concatenate(data_list).flatten().astype(np.float32)
            
            # Transcription logic with automatic language detection
            result = self.model.transcribe(audio_np, fp16=False)
            text = result.get("text", "").strip()
            lang = result.get("language", "unknown").upper()

        if text:
            console.print(Panel(
                f"[bold cyan]Language:[/bold cyan] {lang}\n\n[white]{text}[/white]",
                title="[bold green]Transcript Detected",
                border_style="green",
                expand=False
            ))
        else:
            console.print("[yellow]System: Audio processed, but no speech was identified.[/yellow]")

if __name__ == "__main__":
    # Note: 'turbo' is excellent for accuracy; if memory is tight, use 'small'
    app = GlobalTranscriber(model_size="turbo")
    app.run()