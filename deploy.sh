#!/bin/bash
echo "🔄 Sincronizando cambios..."
git add .
git commit -m "Despliegue automático desde Termux"
git push origin main

echo "🚀 Desplegando en Render..."
# Aquí Render detecta el cambio en GitHub y automáticamente redepliega
