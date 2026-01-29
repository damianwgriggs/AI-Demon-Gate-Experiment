import requests
import json
import secrets
import sys

# --- CONFIGURATION ---
LM_STUDIO_URL = "http://127.0.0.1:1234/v1/chat/completions"
MODEL_NAME = "local-model"
ANU_URL = "https://qrng.anu.edu.au/API/jsonI.php?length=1&type=uint16"

# BLANK SLATE
conversation_history = []

def get_quantum_seed():
    try:
        response = requests.get(ANU_URL, timeout=0.3)
        if response.status_code == 200 and response.json()['success']:
            return response.json()['data'][0]
    except:
        pass
    return secrets.randbits(16)

def generate_quantum_response():
    print("Entity: ", end="", flush=True)
    full_response = ""
    
    for _ in range(150): 
        seed = get_quantum_seed()
        
        payload = {
            "model": MODEL_NAME,
            "messages": conversation_history,
            "max_tokens": 1, 
            
            # --- MELTDOWN SETTINGS ---
            "temperature": 2.0,   # CRANKED TO MAX
            "top_p": 1.0,         # OFF
            "top_k": -1,          # OFF
            "min_p": 0,           # OFF
            
            "seed": seed,
            "stream": False
        }

        try:
            resp = requests.post(LM_STUDIO_URL, json=payload, timeout=30)
            if resp.status_code == 200:
                data = resp.json()
                if 'choices' in data and len(data['choices']) > 0:
                    token = data['choices'][0]['message']['content']
                    if not token: 
                        break
                    print(token, end="", flush=True)
                    full_response += token
                    
                    if conversation_history and conversation_history[-1]["role"] == "assistant":
                        conversation_history[-1]["content"] += token
                    else:
                        conversation_history.append({"role": "assistant", "content": token})
                        
        except Exception:
            break

    print("\n")
    return full_response

# --- INTERACTIVE LOOP ---
print(f"--- QUANTUM OUIJA: MELTDOWN MODE ---")
print("System Prompt: [NONE] | Temp: 2.0")
print("Type 'exit' to close.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break
    
    conversation_history.append({"role": "user", "content": user_input})
    generate_quantum_response()

print("Experiment Closed.")
