import sounddevice as micro
import soundfile as audio_file
import whisper
import ollama
import numpy as np
import time


AUDIO_FILE = 'recording.wav'
SAMPLING_RATE = 16_000 #Voice frequency
DURATION = 5    
OLLAMA_MODEL = 'phi3:mini'

#Load Model Whisper

print('======LOADING WHISPER MODEL=====')
ws_model = whisper.load_model('base')


def transcript_voice():
    print(f'¡Grabando! Procura hablar en este momento por un tiempo {DURATION}')

    audio_data = micro.rec(int(DURATION * SAMPLING_RATE), samplerate=SAMPLING_RATE, channels=1, dtype='float32')
    micro.wait()


    with micro.InputStream(samplerate=SAMPLING_RATE, channels=1, dtype='float32') as stream:
        total_frames = int(SAMPLING_RATE * DURATION)
        audio_data, overflowed = stream.read(total_frames)
        if overflowed:
            print('Aviso: ¡El buffer de audio se desbordó!')


    audio_data = np.squeeze(audio_data)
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
            'content': 'Eres Dona, una asistente personal de inteligencia artificial concisa, inteligente y directa. Responde en español de forma natural.'
        },
        {
            'role': 'user',
            'content': question,
        },
    ])

    ia_answer = answer['message']['content']
    print(f'\n[Jarvis]: {ia_answer}')
    return ia_answer


if __name__ == '__main__':
    question = transcript_voice()
    if question:
        formulate_answer(question)
    else:
        print('There is no any question!')