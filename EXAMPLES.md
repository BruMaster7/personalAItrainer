# Ejemplos de Uso - PersonalTrAIner API

## 📋 Tabla de Contenidos

1. [Configuración Inicial](#configuración-inicial)
2. [Flujo Completo: Registro de Entrenador](#flujo-completo-registro-de-entrenador)
3. [Gestión de Alumnos](#gestión-de-alumnos)
4. [Creación de Rutinas](#creación-de-rutinas)
5. [Asignación de Rutinas](#asignación-de-rutinas)
6. [Uso del Bot de Telegram](#uso-del-bot-de-telegram)

---

## Configuración Inicial

### 1. Instalar dependencias

```bash
cd personAItrainer
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configurar .env

```bash
cp .env.example .env
nano .env  # Editar con tus datos
```

### 3. Crear base de datos y migrar

```bash
createdb personaltrainer
alembic revision --autogenerate -m "Initial schema"
alembic upgrade head
```

### 4. Ejecutar servidor

```bash
uvicorn app.main:app --reload
```

API disponible en: `http://localhost:8000`  
Docs interactivos: `http://localhost:8000/docs`

---

## Flujo Completo: Registro de Entrenador

### Paso 1: Registrar un nuevo entrenador

```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "juan.trainer@gym.com",
    "password": "MiPassword123!"
  }'
```

**Respuesta**:
```json
{
  "id": 1,
  "email": "juan.trainer@gym.com",
  "created_at": "2026-02-02T20:30:00Z"
}
```

### Paso 2: Login para obtener token

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "juan.trainer@gym.com",
    "password": "MiPassword123!"
  }'
```

**Respuesta**:
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer"
}
```

**¡Guardar el token!** Lo necesitarás para todas las siguientes peticiones.

### Paso 3: Verificar información del entrenador

```bash
export TOKEN="eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."

curl -X GET "http://localhost:8000/trainers/me" \
  -H "Authorization: Bearer $TOKEN"
```

---

## Gestión de Alumnos

### Crear un alumno

```bash
curl -X POST "http://localhost:8000/students" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "María González",
    "phone": "+34666123456",
    "telegram_chat_id": "987654321"
  }'
```

**Respuesta**:
```json
{
  "id": 1,
  "trainer_id": 1,
  "name": "María González",
  "phone": "+34666123456",
  "telegram_chat_id": "987654321",
  "created_at": "2026-02-02T20:35:00Z",
  "routines": []
}
```

### Listar todos los alumnos

```bash
curl -X GET "http://localhost:8000/students" \
  -H "Authorization: Bearer $TOKEN"
```

### Ver un alumno específico

```bash
curl -X GET "http://localhost:8000/students/1" \
  -H "Authorization: Bearer $TOKEN"
```

### Actualizar datos de un alumno

```bash
curl -X PUT "http://localhost:8000/students/1" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "phone": "+34666999888"
  }'
```

### Eliminar un alumno

```bash
curl -X DELETE "http://localhost:8000/students/1" \
  -H "Authorization: Bearer $TOKEN"
```

---

## Creación de Rutinas

### Paso 1: Crear una rutina

```bash
curl -X POST "http://localhost:8000/routines" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Día A - Piernas",
    "description": "Rutina enfocada en tren inferior con énfasis en fuerza"
  }'
```

**Respuesta**:
```json
{
  "id": 1,
  "trainer_id": 1,
  "name": "Día A - Piernas",
  "description": "Rutina enfocada en tren inferior con énfasis en fuerza",
  "created_at": "2026-02-02T20:40:00Z",
  "exercises": []
}
```

### Paso 2: Añadir ejercicios a la rutina

#### Ejercicio 1: Sentadillas

```bash
curl -X POST "http://localhost:8000/routines/1/exercises" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Sentadillas con Barra",
    "description": "Bajar hasta que los muslos queden paralelos al suelo",
    "sets": 4,
    "reps": 10,
    "rest_seconds": 120,
    "order": 1
  }'
```

#### Ejercicio 2: Prensa de Piernas

```bash
curl -X POST "http://localhost:8000/routines/1/exercises" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Prensa de Piernas",
    "description": "45 grados, pies al ancho de hombros",
    "sets": 3,
    "reps": 12,
    "rest_seconds": 90,
    "order": 2
  }'
```

#### Ejercicio 3: Extensiones de Cuádriceps

```bash
curl -X POST "http://localhost:8000/routines/1/exercises" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Extensiones de Cuádriceps",
    "description": "Máquina de extensiones, movimiento controlado",
    "sets": 3,
    "reps": 15,
    "rest_seconds": 60,
    "order": 3
  }'
```

### Paso 3: Ver la rutina completa

```bash
curl -X GET "http://localhost:8000/routines/1" \
  -H "Authorization: Bearer $TOKEN"
```

**Respuesta**:
```json
{
  "id": 1,
  "trainer_id": 1,
  "name": "Día A - Piernas",
  "description": "Rutina enfocada en tren inferior con énfasis en fuerza",
  "created_at": "2026-02-02T20:40:00Z",
  "exercises": [
    {
      "id": 1,
      "routine_id": 1,
      "name": "Sentadillas con Barra",
      "description": "Bajar hasta que los muslos queden paralelos al suelo",
      "sets": 4,
      "reps": 10,
      "rest_seconds": 120,
      "order": 1
    },
    {
      "id": 2,
      "routine_id": 1,
      "name": "Prensa de Piernas",
      "description": "45 grados, pies al ancho de hombros",
      "sets": 3,
      "reps": 12,
      "rest_seconds": 90,
      "order": 2
    },
    {
      "id": 3,
      "routine_id": 1,
      "name": "Extensiones de Cuádriceps",
      "description": "Máquina de extensiones, movimiento controlado",
      "sets": 3,
      "reps": 15,
      "rest_seconds": 60,
      "order": 3
    }
  ]
}
```

---

## Asignación de Rutinas

### Asignar rutina a un alumno

```bash
curl -X POST "http://localhost:8000/routines/1/assign" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "student_id": 1
  }'
```

**Respuesta**:
```json
{
  "message": "Rutina 'Día A - Piernas' asignada a María González"
}
```

### Ver alumno con rutinas asignadas

```bash
curl -X GET "http://localhost:8000/students/1" \
  -H "Authorization: Bearer $TOKEN"
```

**Respuesta**:
```json
{
  "id": 1,
  "trainer_id": 1,
  "name": "María González",
  "phone": "+34666999888",
  "telegram_chat_id": "987654321",
  "created_at": "2026-02-02T20:35:00Z",
  "routines": [
    {
      "id": 1,
      "name": "Día A - Piernas",
      "description": "Rutina enfocada en tren inferior con énfasis en fuerza"
    }
  ]
}
```

---

## Uso del Bot de Telegram

### Configurar Webhook

```bash
# Si usas ngrok para desarrollo local
ngrok http 8000

# Output: https://abc123.ngrok.io

# Configurar webhook de Telegram
curl -X POST "https://api.telegram.org/bot<TU_BOT_TOKEN>/setWebhook?url=https://abc123.ngrok.io/telegram/webhook"
```

### Interacción del Alumno con el Bot

El alumno (María González con telegram_chat_id: 987654321) puede:

#### 1. Iniciar conversación

**Alumno envía**: `/start`

**Bot responde**:
```
¡Hola María González! 👋

Bienvenido a PersonalTrAIner. Soy tu asistente virtual de entrenamiento.

Comandos disponibles:
/rutinas - Ver tus rutinas asignadas
/rutina [nombre] - Ver ejercicios de una rutina específica

También puedes hacerme preguntas sobre ejercicios y entrenamiento.
```

#### 2. Ver rutinas asignadas

**Alumno envía**: `/rutinas`

**Bot responde**:
```
📋 *Tus rutinas (1):*

• *Día A - Piernas*
  _Rutina enfocada en tren inferior con énfasis en fuerza_
  (3 ejercicios)

Usa `/rutina [nombre]` para ver los ejercicios de una rutina.
```

#### 3. Ver detalles de una rutina

**Alumno envía**: `/rutina Día A - Piernas`

**Bot responde**:
```
💪 *Día A - Piernas*
_Rutina enfocada en tren inferior con énfasis en fuerza_

*1. Sentadillas con Barra*
   Series: 4 x 10 repeticiones
   Descanso: 2min 0seg
   ℹ️ Bajar hasta que los muslos queden paralelos al suelo

*2. Prensa de Piernas*
   Series: 3 x 12 repeticiones
   Descanso: 1min 30seg
   ℹ️ 45 grados, pies al ancho de hombros

*3. Extensiones de Cuádriceps*
   Series: 3 x 15 repeticiones
   Descanso: 1min 0seg
   ℹ️ Máquina de extensiones, movimiento controlado

💡 Tip: Puedes pedirme que te explique cualquier ejercicio!
```

#### 4. Hacer preguntas a la IA

**Alumno envía**: `¿Cómo hago bien las sentadillas?`

**Bot responde** (generado por Claude):
```
¡Excelente pregunta! Aquí te explico la técnica correcta para las sentadillas:

**Posición inicial:**
- Pies al ancho de hombros
- Barra apoyada en la parte alta de la espalda
- Mirada al frente

**Ejecución:**
1. Baja controladamente flexionando rodillas y caderas
2. Mantén la espalda recta y el core activado
3. Baja hasta que los muslos estén paralelos al suelo
4. Empuja con los talones para subir

**Músculos trabajados:**
- Cuádriceps (principal)
- Glúteos
- Isquiotibiales
- Core

**Errores comunes:**
- Rodillas hacia adentro
- Espalda redondeada
- No bajar lo suficiente

**Consejo:** Comienza con poco peso y enfócate en dominar la técnica. ¡La forma es más importante que el peso!
```

---

## Scripts Python de Ejemplo

### Script completo para crear un entrenador y su primera rutina

```python
import requests

BASE_URL = "http://localhost:8000"

# 1. Registrar entrenador
response = requests.post(
    f"{BASE_URL}/auth/register",
    json={
        "email": "carlos@gym.com",
        "password": "SecurePass123"
    }
)
print("Entrenador registrado:", response.json())

# 2. Login
response = requests.post(
    f"{BASE_URL}/auth/login",
    json={
        "email": "carlos@gym.com",
        "password": "SecurePass123"
    }
)
token = response.json()["access_token"]
headers = {"Authorization": f"Bearer {token}"}
print(f"Token obtenido: {token[:20]}...")

# 3. Crear alumno
response = requests.post(
    f"{BASE_URL}/students",
    headers=headers,
    json={
        "name": "Pedro Sánchez",
        "phone": "+34677888999",
        "telegram_chat_id": "111222333"
    }
)
student = response.json()
print(f"Alumno creado: {student['name']} (ID: {student['id']})")

# 4. Crear rutina
response = requests.post(
    f"{BASE_URL}/routines",
    headers=headers,
    json={
        "name": "Push Day",
        "description": "Pecho, hombros y tríceps"
    }
)
routine = response.json()
print(f"Rutina creada: {routine['name']} (ID: {routine['id']})")

# 5. Añadir ejercicios
exercises = [
    {
        "name": "Press Banca",
        "description": "Con barra libre",
        "sets": 4,
        "reps": 8,
        "rest_seconds": 120,
        "order": 1
    },
    {
        "name": "Press Militar",
        "description": "De pie con barra",
        "sets": 3,
        "reps": 10,
        "rest_seconds": 90,
        "order": 2
    },
    {
        "name": "Fondos en Paralelas",
        "description": "Enfoque en tríceps",
        "sets": 3,
        "reps": 12,
        "rest_seconds": 60,
        "order": 3
    }
]

for exercise in exercises:
    response = requests.post(
        f"{BASE_URL}/routines/{routine['id']}/exercises",
        headers=headers,
        json=exercise
    )
    print(f"  ✓ Ejercicio añadido: {exercise['name']}")

# 6. Asignar rutina al alumno
response = requests.post(
    f"{BASE_URL}/routines/{routine['id']}/assign",
    headers=headers,
    json={"student_id": student['id']}
)
print(f"\n✅ {response.json()['message']}")

# 7. Verificar asignación
response = requests.get(
    f"{BASE_URL}/students/{student['id']}",
    headers=headers
)
student_full = response.json()
print(f"\nAlumno '{student_full['name']}' tiene {len(student_full['routines'])} rutina(s) asignada(s)")
```

---

## Verificación del Sistema

### Health Check

```bash
curl http://localhost:8000/health
```

**Respuesta**:
```json
{"status": "healthy"}
```

### Documentación Interactiva

Visita: `http://localhost:8000/docs`

Allí puedes:
- Ver todos los endpoints
- Probar las peticiones directamente desde el navegador
- Ver los schemas de datos
- Autenticarte con el token JWT

---

## Próximos Pasos

1. **Personalización**: Adapta los modelos a tus necesidades específicas
2. **Testing**: Añade tests con pytest
3. **Despliegue**: Configura para producción (usar .env real, HTTPS, etc.)
4. **Monitoreo**: Añade logging y métricas
5. **Extensiones**: Implementa tracking de progreso, imágenes de ejercicios, etc.

---

**¡El sistema está 100% funcional y listo para usar!** 🚀
