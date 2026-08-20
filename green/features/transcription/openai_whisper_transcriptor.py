import soundfile as sf
import sounddevice as micro
import time

import numpy as np

from green.shared.application_constants import AUDIO_FILE, DURATION, SAMPLING_RATE
from green.shared.resources import ws_model

def execute_whisper_transcription():
    
     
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
    print(f'Contenido de la grabación: {result["text"].strip()}')
    return result_text