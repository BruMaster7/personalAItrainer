# PersonalTrAIner MVP

Plataforma de entrenamiento físico con soporte multi-entrenador y chat por Telegram con IA.

## 🎯 Características

- ✅ **Multi-tenancy**: Múltiples entrenadores con datos aislados
- ✅ **Gestión de alumnos**: CRUD completo con asignación por Telegram
- ✅ **Rutinas y ejercicios**: Creación y asignación flexible
- ✅ **Bot de Telegram**: Comandos interactivos para alumnos
- ✅ **IA integrada**: Explicaciones de ejercicios con Claude
- ✅ **API RESTful**: Endpoints documentados con FastAPI

## 🏗️ Arquitectura

```
personAItrainer/
├── app/
│   ├── models/          # SQLAlchemy models (database layer)
│   ├── schemas/         # Pydantic schemas (validation)
│   ├── routers/         # API endpoints (presentation layer)
│   ├── services/        # Business logic
│   ├── utils/           # Utilities (security, etc.)
│   ├── config.py        # Configuration management
│   ├── database.py      # Database setup
│   ├── dependencies.py  # FastAPI dependencies
│   └── main.py          # Application entry point
├── alembic/             # Database migrations
└── requirements.txt     # Python dependencies
```

### Stack Tecnológico

- **Python 3.11+**
- **FastAPI** - Framework web asíncrono
- **PostgreSQL** - Base de datos
- **SQLAlchemy** - ORM
- **Alembic** - Migraciones de BD
- **JWT** - Autenticación
- **Telegram Bot API** - Webhook
- **Anthropic Claude** - IA para explicaciones

## 🚀 Instalación

### 1. Requisitos previos

- Python 3.11+
- PostgreSQL 14+
- Git

### 2. Clonar y configurar entorno virtual

```bash
cd personAItrainer
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Copiar el archivo de ejemplo y editarlo:

```bash
cp .env.example .env
```

Editar `.env` con tus credenciales:

```ini
DATABASE_URL=postgresql://user:password@localhost:5432/personaltrainer
SECRET_KEY=tu-clave-secreta-aqui
TELEGRAM_BOT_TOKEN=tu-bot-token
TELEGRAM_WEBHOOK_URL=https://tu-dominio.com/telegram/webhook
ANTHROPIC_API_KEY=tu-api-key-de-anthropic
```

### 5. Crear base de datos PostgreSQL

```bash
createdb personaltrainer
```

### 6. Ejecutar migraciones

```bash
# Generar la primera migración
alembic revision --autogenerate -m "Initial migration"

# Aplicar migraciones
alembic upgrade head
```

### 7. Ejecutar la aplicación

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

La API estará disponible en: `http://localhost:8000`

Documentación interactiva: `http://localhost:8000/docs`

## 📡 Configurar Telegram Bot

### 1. Crear el bot con BotFather

1. Hablar con [@BotFather](https://t.me/botfather) en Telegram
2. Usar `/newbot` y seguir las instrucciones
3. Guardar el token en `.env`

### 2. Configurar webhook

Ejecutar con tu URL pública (usar ngrok para desarrollo):

```bash
curl -X POST "https://api.telegram.org/bot<TU_BOT_TOKEN>/setWebhook?url=<TU_URL>/telegram/webhook"
```

Para desarrollo local con ngrok:

```bash
ngrok http 8000
# Usar la URL https de ngrok en el comando anterior
```

## 📚 Uso de la API

### Registro de entrenador

```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"email": "trainer@example.com", "password": "secure123"}'
```

### Login

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email": "trainer@example.com", "password": "secure123"}'
```

Respuesta:
```json
{
  "access_token": "eyJ0eXAiOiJKV1Q...",
  "token_type": "bearer"
}
```

### Crear un alumno

```bash
curl -X POST "http://localhost:8000/students" \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Juan Pérez",
    "phone": "+34666777888",
    "telegram_chat_id": "123456789"
  }'
```

### Crear una rutina

```bash
curl -X POST "http://localhost:8000/routines" \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Día A - Piernas",
    "description": "Rutina de pierna con énfasis en fuerza"
  }'
```

### Añadir ejercicios a la rutina

```bash
curl -X POST "http://localhost:8000/routines/1/exercises" \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Sentadillas",
    "description": "Con barra libre",
    "sets": 4,
    "reps": 10,
    "rest_seconds": 120,
    "order": 1
  }'
```

### Asignar rutina a alumno

```bash
curl -X POST "http://localhost:8000/routines/1/assign" \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"student_id": 1}'
```

## 🤖 Comandos de Telegram

Los alumnos pueden interactuar con el bot usando:

- `/start` - Mensaje de bienvenida
- `/rutinas` - Ver rutinas asignadas
- `/rutina Día A - Piernas` - Ver ejercicios de una rutina específica
- Texto libre - Hacer preguntas sobre ejercicios (respondidas por IA)

## 🧠 Decisiones Arquitectónicas

### 1. Clean Architecture en Capas

**Decisión**: Separar la aplicación en capas (models, schemas, services, routers).

**Razón**: 
- Facilita el testing unitario
- Permite cambiar implementaciones sin afectar otras capas
- Código más mantenible y escalable

### 2. Multi-tenancy a Nivel de Datos

**Decisión**: Cada entrenador tiene un `trainer_id` en sus recursos y las consultas filtran por él.

**Razón**:
- Simplicidad en el modelo de datos
- Fácil de implementar y mantener
- Aislamiento de datos garantizado por queries

### 3. JWT para Autenticación

**Decisión**: Tokens JWT con duración de 7 días por defecto.

**Razón**:
- Stateless (no requiere almacenar sesiones)
- Escalable horizontalmente
- Estándar de la industria

### 4. Servicio de IA Aislado

**Decisión**: `AIService` como clase independiente con interfaz clara.

**Razón**:
- Fácil de reemplazar por otro LLM
- Testeable de forma aislada
- Costos de IA controlables

### 5. Webhook de Telegram

**Decisión**: Usar webhook en lugar de polling.

**Razón**:
- Menor latencia en respuestas
- Más eficiente en recursos
- Escalable para múltiples bots

### 6. Alembic para Migraciones

**Decisión**: Usar Alembic en lugar de `create_all()`.

**Razón**:
- Control de versiones del schema
- Migraciones reversibles
- Despliegues sin downtime

## 🔐 Seguridad

- ✅ Passwords hasheados con bcrypt
- ✅ JWT con expiración configurable
- ✅ Multi-tenancy con filtros a nivel de query
- ✅ Validación de datos con Pydantic
- ✅ CORS configurable por entorno

## 📈 Escalabilidad

El sistema está diseñado para escalar:

1. **Horizontal**: FastAPI + PostgreSQL soportan múltiples instancias
2. **Multi-tenancy**: Datos aislados por entrenador
3. **Async**: Telegram y AI services son asíncronos
4. **Cacheable**: Respuestas de IA pueden cachearse

## 🧪 Testing (Próximos pasos)

```bash
# Estructura sugerida
tests/
├── test_auth.py
├── test_students.py
├── test_routines.py
├── test_telegram.py
└── test_ai_service.py
```

## 📝 Licencia

MIT

## 👥 Contribuir

1. Fork el proyecto
2. Crear branch (`git checkout -b feature/nueva-funcionalidad`)
3. Commit cambios (`git commit -am 'Añadir nueva funcionalidad'`)
4. Push al branch (`git push origin feature/nueva-funcionalidad`)
5. Crear Pull Request

---

**Desarrollado con** ❤️ **usando FastAPI, PostgreSQL y Claude AI**
