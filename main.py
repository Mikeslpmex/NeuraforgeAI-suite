import os
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# Configuración de Bots del Ecosistema
BOTS_DATA = [
    {
        "id": "botcoins",
        "name": "botcoins®",
        "icon": "💰",
        "desc": "Inversión y economía. Token oficial del ecosistema.",
        "promo": "🔥 ¡OFERTA INICIAL DE LANZAMIENTO: $0.50 USD POR BOTCOIN! 🔥",
        "link": "https://t.me/Botcoins_bot"
    },
    {
        "id": "botgames",
        "name": "botgames®",
        "icon": "🎮",
        "desc": "Sincronización con Microsoft Xbox Live, logros y recompensas.",
        "promo": None,
        "link": "https://t.me/Botgames_bot"
    },
    {
        "id": "botstrade",
        "name": "botstrade®",
        "icon": "📈",
        "desc": "Trading e indicadores automatizados en tiempo real.",
        "promo": None,
        "link": "https://t.me/Botstrade_bot"
    },
    {
        "id": "botlegal",
        "name": "botlegal®",
        "icon": "⚖️",
        "desc": "Asistencia y orientación legal automatizada.",
        "promo": None,
        "link": "https://t.me/Botlegal_bot"
    },
    {
        "id": "botlove",
        "name": "botlove (+18)",
        "icon": "❤️",
        "desc": "Romance, afinidad y simulaciones avanzadas.",
        "promo": None,
        "link": "https://t.me/Botlove_bot"
    },
    {
        "id": "botsdeportes",
        "name": "botsdeportes®",
        "icon": "🏆",
        "desc": "Resultados, estadísticas deportivas y pronósticos.",
        "promo": None,
        "link": "https://t.me/Botsdeportes_bot"
    },
    {
        "id": "botscasino",
        "name": "botscasino®",
        "icon": "🎰",
        "desc": "Juegos de azar, ruleta y entretenimiento.",
        "promo": None,
        "link": "https://t.me/Botscasino_bot"
    }
]

@app.route('/')
def index():
    return render_template('panel.html', bots=BOTS_DATA)

@app.route('/api/v1/health')
def health_check():
    return jsonify({"status": "online", "system": "Neuraforge AI Suite"}), 200

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
