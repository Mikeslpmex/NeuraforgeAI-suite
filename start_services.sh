#!/data/data/com.termux/files/usr/bin/bash
source ~/.env

# Levantar API Flask
nohup python main.py &
termux-notification --title "NeuraforgeAI API" --content "API levantada en puerto 5000" --priority high

# Levantar Bot Telegram
nohup python src/bots/telegram_bot.py &
termux-notification --title "NeuraforgeAI Bot" --content "Bot @${TELEGRAM_BOT_USERNAME} iniciado" --priority high

# Levantar módulo de pagos
nohup python src/payments/oxxo.py &
termux-notification --title "NeuraforgeAI Pagos" --content "Módulo OXXO/Stripe activo" --priority high	

