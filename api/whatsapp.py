from fastapi import FastAPI, Request
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
OWNER_PHONE = os.getenv("OWNER_PHONE")  # exemple : +22899999999

@app.post("/")
async def handle_message(request: Request):
    data = await request.json()
    
    # Extraction des infos du message (à adapter selon le service utilisé)
    user_msg = data.get("message", "").lower()
    user_number = data.get("from", "")

    if "bonjour" in user_msg or "salut" in user_msg:
        return {"reply": "Salut 👋 ! Je suis l'assistante IA de Paul. Souhaitez-vous discuter avec :\n1️⃣ Moi (IA)\n2️⃣ Paul (personnel humain)"}

    if user_msg.strip() == "1":
        return {"reply": "Super ! Posez-moi votre question sur la cybersécurité 🔐."}

    if user_msg.strip() == "2":
        return {"reply": f"D'accord. Vous allez être mis en relation avec Paul directement au numéro {OWNER_PHONE}"}

    # Si l'utilisateur veut parler à l'IA
    if user_msg:
        deepseek_response = get_deepseek_response(user_msg)
        return {"reply": deepseek_response}

    return {"reply": "Je n'ai pas compris votre message. Veuillez répondre 1 ou 2."}


def get_deepseek_response(prompt):
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }

    body = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "Tu es un assistant en cybersécurité pour les étudiants."},
            {"role": "user", "content": prompt}
        ]
    }

    res = requests.post("https://api.deepseek.com/v1/chat/completions", headers=headers, json=body)

    if res.status_code == 200:
        return res.json()["choices"][0]["message"]["content"]
    else:
        return "Désolé, une erreur est survenue avec l'Assistante de Paul."