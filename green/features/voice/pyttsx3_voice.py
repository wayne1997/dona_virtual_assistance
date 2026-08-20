from green.shared.resources import engine_pyttsx3

def execute_pyttsx3_voice(message: str):

    print('Reproduciendo la voz robotizada')
    engine_pyttsx3.say(message)
    engine_pyttsx3.runAndWait()