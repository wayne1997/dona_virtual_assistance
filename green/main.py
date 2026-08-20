from green.features.brain.mistral_brain import execute_mistral_model
from green.features.transcription.openai_whisper_transcriptor import execute_whisper_transcription
from green.features.voice.kokoro_voice import execute_kokoro_voice

if __name__ == '__main__':
    question = execute_whisper_transcription()
    if question:
       ia_answer = execute_mistral_model(question)
       execute_kokoro_voice(ia_answer)
    else:
        print('There is no any question!')