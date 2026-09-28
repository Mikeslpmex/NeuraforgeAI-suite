from flask import Flask, request, jsonify
import requests, os

app = Flask(__name__)

OXXO_API_KEY = os.getenv("OXXO_API_KEY")
OXXO_API_URL = os.getenv("OXXO_API_URL")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

# Crear referencia OXXO
@app.route("/api/payments/oxxo", methods=["POST"])
def create_oxxo_reference():
    data = request.json
    payload = {
        "amount": data.get("amount"),
        "currency": "MXN",
        "name": data.get("name"),
        "email": data.get("email"),
        "merchantReferenceCode": data.get("reference")
    }
    headers = {
        "Authorization": OXXO_API_KEY,
        "accept": "application/json",
        "content-type": "application/json"
    }
    r = requests.post(OXXO_API_URL, json=payload, headers=headers)
    return jsonify(r.json())
    
@app.route('/')
def home():
    return "Neuraforge AI Suite API is running"
    
    # Webhook de confirmación
@app.route("/api/payments/oxxo/webhook", methods=["POST"])
def oxxo_webhook():
    event = request.json
    user_id = event.get("customer", {}).get("id")
    status = event.get("status")

    if status == "CONFIRMED":
        # Aquí activas el modo premium en tu bot
        activar_premium(user_id)

    return jsonify({"status": "ok"})

def activar_premium(user_id):
    # Ejemplo: mandar mensaje al usuario en Telegram
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {"chat_id": user_id, "text": "✅ Pago confirmado, tu cuenta ahora es Premium"}
    requests.post(url, json=payload)
