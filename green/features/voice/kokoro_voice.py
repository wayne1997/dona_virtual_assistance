
import sounddevice as sd
from green.shared.resources import engine_kokoro

def execute_kokoro_voice(thought: str):
    generator = engine_kokoro(thought, voice='em_alex')
    for _, _, audio in generator:
        sd.play(audio, 24_000)
        sd.wait()