import ollama
from green.shared.application_constants import OLLAMA_MODEL

def execute_mistral_model(prompt: str):
    print('Procesando respuesta con ollama')
    
    answer = ollama.chat(model=OLLAMA_MODEL, messages=[
        {
            'role': 'system',
            'content': 'Te llamas "Green", un asistente personal de inteligencia artificial conciso, inteligente y directo. Responde en español de forma natural. Pero eres hablande inglés nativo'
        },
        {
            'role': 'user',
            'content': prompt,
        },
    ])
    
    ia_answer = answer['message']['content']
    print(f'\n[Green]: {ia_answer}')
    return ia_answer