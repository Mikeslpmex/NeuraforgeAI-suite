#!/data/data/com.termux/files/usr/bin/bash

cd ~/NeuraforgeAI-Suite

# 🔄 Sincronizar cambios del servidor
git pull origin main

# 🚀 Subir cambios y activar despliegue automático
git add .
git commit -m "Sync + Deploy desde Termux"
git push origin main

# 🔔 Notificación en Android
termux-notification --title "NeuraforgeAI" --content "Sincronización y despliegue completados"
