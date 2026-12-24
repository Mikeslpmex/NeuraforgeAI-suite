#!/data/data/com.termux/files/usr/bin/bash
# ============================================
# NeuraforgeAI-Suite Setup Script (Termux)
# Inspirado en Nicegram, con créditos a sus creadores
# ============================================

# Colores y banner
echo -e "\033[1;32m"
echo "============================================"
echo "   NeuraforgeAI-Suite :: Termux Installer   "
echo "============================================"
echo -e "\033[0m"

# 1. Actualizar paquetes
pkg update -y && pkg upgrade -y

# 2. Instalar dependencias básicas
pkg install git python nodejs npm curl -y

# 3. Instalar y configurar virtualenv
pip install virtualenv
virtualenv venv
source venv/bin/activate

# 4. Clonar el repo público
git clone https://github.com/https-neuraforge-ai.git
cd https-neuraforge-ai

# 5. Instalar dependencias Python
pip install -r requirements.txt

# 6. Instalar dependencias Node (si aplica frontend)
if [ -f package.json ]; then
  npm install
fi

# 7. Configurar Procfile para Render/Vercel
echo "web: python main.py" > Procfile

# 8. Variables de entorno (ejemplo)
export FLASK_APP=main.py
export FLASK_ENV=production
export API_URL="https://go-chatbots.onrender.com"

# 9. Lanzar servidor local (para pruebas)
nohup python main.py &
https://go-chatbots.onrender.com
# 10. Mensaje final
echo -e "\033[1;32m"
echo "============================================"
echo " NeuraforgeAI-Suite instalado y operativo!  "
echo " API pública lista en: http://127.0.0.1:5000"
echo "============================================"
echo -e "\033[0m"
