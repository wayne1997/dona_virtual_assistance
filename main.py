import sounddevice as micro
import soundfile as sf
import whisper
import ollama
import numpy as np
import time
import subprocess
import os
import pyttsx3


AUDIO_FILE = 'recording.wav'
SAMPLING_RATE = 16_000 #Voice frequency
DURATION = 5    
OLLAMA_MODEL = 'mistral'

#Load Model Whisper

print('======LOADING WHISPER MODEL=====')
ws_model = whisper.load_model('base')
engine = pyttsx3.init()

def transcript_voice():
    print(f'¡Grabando! Procura hablar en este momento por un tiempo {DURATION}')

    with micro.InputStream(samplerate=SAMPLING_RATE, channels=1, dtype='float32') as stream:
        total_frames = int(SAMPLING_RATE * DURATION)
        audio_data, overflowed = stream.read(total_frames)
        if overflowed:
            print('Aviso: ¡El buffer de audio se desbordó!')


    audio_data = np.squeeze(audio_data)

    sf.write(AUDIO_FILE, audio_data, SAMPLING_RATE)
    start = time.time()
    result = ws_model.transcribe(AUDIO_FILE, language='es')
    result_text= result['text'].strip()
    end = time.time()

    

    print(f'¡Texto detectado! {start - end: .2f} segundos:')
    print(f'Contenido de la grabación: {result['text'].strip()}')
    return result_text

def formulate_answer(question: str):
    print('Procesando respuesta con ollama')

    answer = ollama.chat(model=OLLAMA_MODEL, messages=[
        {
            'role': 'system',
            'content': 'Te llamas "Green", un asistente personal de inteligencia artificial conciso, inteligente y directo. Responde en español de forma natural. Pero eres hablande inglés nativo'
        },
        {
            'role': 'user',
            'content': question,
        },
    ])

    ia_answer = answer['message']['content']
    print(f'\n[Green]: {ia_answer}')
    return ia_answer


def speak(text: str):
    print('Reproduciendo la voz rotizada')
    engine.say(text)
    engine.runAndWait()


if __name__ == '__main__':
    question = transcript_voice()
    if question:
       ia_answer = formulate_answer(question)
       speak(ia_answer)
    else:
        print('There is no any question!')