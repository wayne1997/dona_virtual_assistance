import whisper
import pyttsx3
from kokoro import KPipeline

ws_model = whisper.load_model('base')


engine_pyttsx3 = pyttsx3.init()


engine_kokoro = KPipeline(lang_code='e')

