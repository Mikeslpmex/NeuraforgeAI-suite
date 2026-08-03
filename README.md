# 🚀 NeuraForge AI Suite - Sistema Integral de Bots

> Suite completa de bots inteligentes para Telegram inspirada en Nicegram, con sistema de crecimiento, pagos integrados y actualizaciones automáticas.

## 📋 Características

- **Multi-Bot Management**: Crea y gestiona múltiples bots Telegram
- **Sistema de Crecimiento**: 3 niveles de nodos (Básico → Avanzado → Maestro)
- **Pagos Integrados**: Bitso, Binance, Google Pay, Crypto
- **Token $NFG**: Blockchain simulado tipo ERC-20
- **Actualizaciones Automáticas**: Sistema "Colmena" de distribución
- **Agentes Inteligentes**: Modo escucha y respuestas por keywords
- **Licencias Únicas**: Sistema de serial/QR para cada bot

## 🏗️ Arquitectura

```
neuraforge-ai-suite/
├── core/                        # Motor principal
│   ├── payment/                 # Sistema de pagos (Bitso, Binance, Crypto)
│   ├── growth/                  # Sistema de crecimiento (nodos)
│   ├── security/                # Sistema de seguridad e IDs
│   ├── database/                # Modelos de base de datos
│   ├── bots/                    # Motor de bots
│   └── token/                   # Token $NFG
├── api/                         # API REST (FastAPI)
├── services/                    # Servicios externos
├── templates/                   # HTML/Frontend
├── config/                      # Configuración
├── logs/                        # Registros
└── tests/                       # Tests

```

## ⚙️ Instalación

### Requisitos
- Python 3.9+
- PostgreSQL (o SQLite para desarrollo)
- API Keys de Bitso/Binance (opcional)

### Setup

```bash
# Clonar repositorio
git clone https://github.com/Mike-orion-bot/NeuraforgeAI-suite.git
cd NeuraforgeAI-suite

# Crear virtualenv
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env
# Editar .env con tus valores

# Inicializar base de datos
python -m core.database.init

# Ejecutar
python main.py
```

## 🔑 Configuración Rápida

### Variables de Entorno (.env)

```env
# Telegram
MULTIBOT_TELEGRAM_TOKEN=your_token_here
AFFILIATE_TELEGRAM_TOKEN=your_affiliate_token

# Bitso (Pagos MXN + Crypto)
BITSO_API_KEY=your_key
BITSO_API_SECRET=your_secret
BITSO_WEBHOOK_SECRET=your_webhook_secret

# Binance (Crypto)
BINANCE_API_KEY=your_key
BINANCE_API_SECRET=your_secret

# Google Pay
GOOGLE_PAY_MERCHANT_ID=BCR2DN4T27S72B6T

# Base de datos
DATABASE_URL=sqlite:///neuraforge.db
# O para PostgreSQL:
# DATABASE_URL=postgresql://user:password@localhost/neuraforge

# App
DEBUG=false
ENVIRONMENT=production
LOG_LEVEL=INFO
```

## 📊 Casos de Uso

### 1. Crear un Bot con Licencia
```python
from core.bot_builder import BotFactory
from core.payment import bitso_processor

# Crear licencia
license_info = BotFactory.generate_license("sat", "user@example.com")

# Crear bot
bot = BotFactory.create_bot(
    bot_type="sat",
    token="YOUR_BOT_TOKEN",
    license_key=license_info['license_key']
)
```

### 2. Procesar Donación y Upgrade
```python
from core.growth_manager import growth_manager
from core.payment import bitso_processor

# Crear enlace de pago
payment = await bitso_processor.create_growth_payment(
    bot_id="bot_123",
    node_name="nivel_2",
    amount=500.0,
    currency="MXN"
)

# El webhook auto-actualiza cuando se completa el pago
```

### 3. Enviar Actualización a Todos los Bots
```python
from core.updater import UpdateManager

updater = UpdateManager()
result = await updater.push_update(
    version="3.2.0",
    description="Nuevas features",
    update_type="minor",
    file_url="https://github.com/..."
)
```

## 📁 Módulos Principales

### `core/payment/`
- **bitso_processor.py** - Pagos en MXN y Crypto
- **binance_processor.py** - Integración Binance
- **crypto_gateway.py** - Gateway de múltiples cryptos
- **processor.py** - Procesador básico QR

### `core/growth/`
- **growth_manager.py** - Gestor del sistema de nodos
- **models.py** - Modelos de crecimiento

### `core/security/`
- **id_system.py** - Sistema de IDs seguros
- **encryption.py** - Encriptación

### `core/database/`
- **models.py** - Modelos principales
- **growth_models.py** - Modelos de crecimiento
- **payment_models.py** - Modelos de pagos

## 🔄 Flujos Principales

### Flujo de Donación → Upgrade

```
Usuario dona $500 MXN
         ↓
Bitso procesa pago
         ↓
Webhook recibe confirmación
         ↓
Growth manager detecta upgrade
         ↓
Bot sube de nivel_1 → nivel_2
         ↓
Se desbloquean nuevas features
         ↓
Token $NFG se asigna al usuario
```

### Flujo de Actualización ("Colmena")

```
Admin empuja update v3.2.0
         ↓
Se almacena en BD
         ↓
Cada bot consulta /api/check-updates
         ↓
Si hay update nuevo, descarga
         ↓
Se reinicia automáticamente
         ↓
Nueva versión activa
```

## 🧪 Testing

```bash
# Tests unitarios
pytest tests/unit/

# Tests de integración
pytest tests/integration/

# Coverage
pytest --cov=core tests/
```

## 📚 API Endpoints

### Botones
- `POST /api/create-bot` - Crear nuevo bot
- `GET /api/bot/{license_key}/status` - Estado del bot
- `PUT /api/bot/{license_key}/config` - Actualizar config

### Pagos
- `POST /api/payments/create` - Crear enlace de pago
- `GET /api/payments/{payment_id}/status` - Estado del pago
- `POST /webhook/payments` - Webhook de Bitso

### Crecimiento
- `GET /api/growth/{bot_id}/status` - Estado de crecimiento
- `POST /api/growth/{bot_id}/upgrade` - Forzar upgrade
- `GET /api/growth/{bot_id}/dashboard` - Dashboard

### Actualizaciones
- `GET /api/check-updates/{license_key}` - Verificar updates
- `POST /admin/push-update` - Empujar update (ADMIN)

## 🔐 Seguridad

- ✅ Validación de todos los inputs
- ✅ Rate limiting en APIs
- ✅ Encriptación de datos sensibles
- ✅ HTTPS obligatorio en producción
- ✅ Webhooks verificados con firma HMAC
- ✅ Permisos basados en roles

## 📈 Monitoreo

```bash
# Ver logs en tiempo real
tail -f logs/neuraforge.log

# Monitoreo de pagos
curl http://localhost:8000/api/admin/payment-stats

# Estado de bots
curl http://localhost:8000/api/admin/bots-status
```

## 🚀 Deployment

### Docker
```bash
docker-compose up -d
```

### Railway.app
```bash
railway up
```

### Heroku
```bash
git push heroku main
```

## 🤝 Contribuir

Estamos abiertos a contribuciones. Por favor:
1. Fork el repositorio
2. Crea una rama (`git checkout -b feature/AmazingFeature`)
3. Commit cambios (`git commit -m 'Add AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo licencia MIT. Ver `LICENSE` para detalles.

## 🙏 Créditos

Inspirado en [Nicegram](https://nicegram.app) y su equipo de desarrollo.

## 📞 Soporte

- Issues: https://github.com/Mike-orion-bot/NeuraforgeAI-suite/issues
- Email: support@neuraforge.ai

---

**Versión**: 3.1.0  
**Última actualización**: Agosto 2026
