# ONMI STREAM — Notification Service

A production-ready, multi-channel notification microservice built with **Python FastAPI** for the ONMI STREAM OTT platform. Handles email, SMS, and push notification delivery triggered by Kafka events from other microservices.

---

## Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Environment Variables](#environment-variables)
- [API Endpoints](#api-endpoints)
- [Kafka Events](#kafka-events)
- [Email Templates](#email-templates)
- [Database](#database)
- [Docker](#docker)
- [Testing](#testing)
- [Contributing](#contributing)

---

## Overview

The Notification Service is a **Supporting Service** in the ONMI STREAM microservices architecture. It is responsible for:

- Consuming events from Kafka topics published by other microservices
- Sending notifications via **Email** (SendGrid), **SMS** (Twilio), and **Push** (Firebase FCM)
- Storing notification history in PostgreSQL
- Managing per-user notification preferences
- Retrying failed notifications via Celery workers

---

## Architecture
```
Other Microservices
    │
    ▼
Apache Kafka
    │
    ▼
Notification Service (this service)
    ├── Email Service    → SendGrid / SMTP
    ├── SMS Service      → Twilio
    └── Push Service     → Firebase FCM
    │
    ▼
PostgreSQL (notification logs + preferences)
Redis (Celery broker + result backend)
```

**Position in ONMI STREAM platform:**
- Sits behind **Kong API Gateway** with JWT authentication
- Consumes events from `user.events`, `subscription.events`, `payment.events`, `device.events`
- Runs as an independent, horizontally scalable microservice

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Framework | Python FastAPI |
| Database | PostgreSQL 15+ with SQLAlchemy (async) |
| Migrations | Alembic |
| Message Queue | Apache Kafka (aiokafka) |
| Task Queue | Celery + Redis |
| Email | SendGrid + SMTP fallback |
| SMS | Twilio |
| Push | Firebase Cloud Messaging |
| Containerization | Docker + Docker Compose |
| Authentication | JWT (python-jose) |
| Validation | Pydantic v2 |
| ASGI Server | Uvicorn + Gunicorn |

---

## Project Structure
```
onmi-stream-notifications-service/
├── app/
│   ├── main.py                         # FastAPI application entry point
│   ├── core/
│   │   ├── config.py                   # Pydantic settings
│   │   ├── logging.py                  # Logging configuration
│   │   └── security.py                 # JWT verification
│   ├── db/
│   │   └── session.py                  # Database session management
│   ├── models/
│   │   └── notification.py             # SQLAlchemy models
│   ├── schemas/
│   │   └── notification.py             # Pydantic schemas
│   ├── services/
│   │   ├── notification_service.py     # Core notification logic
│   │   ├── email_service.py            # Email delivery (SendGrid/SMTP)
│   │   ├── sms_service.py              # SMS delivery (Twilio)
│   │   └── push_service.py             # Push delivery (Firebase)
│   ├── kafka/
│   │   ├── consumer.py                 # Kafka consumer
│   │   └── handlers.py                 # Event handlers
│   ├── workers/
│   │   ├── celery_app.py               # Celery configuration
│   │   └── tasks.py                    # Async tasks
│   ├── api/v1/endpoints/
│   │   ├── notifications.py            # Notification endpoints
│   │   └── preferences.py              # Preference endpoints
│   └── templates/email/
│       ├── welcome.html
│       ├── payment_receipt.html
│       ├── payment_failed.html
│       ├── subscription_created.html
│       ├── subscription_expiring.html
│       └── device_registered.html
├── alembic/                            # Database migrations
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── alembic.ini
├── .env.example
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.11+
- PostgreSQL 15+
- Redis 7+
- Apache Kafka
- Docker Desktop 

### Local Setup

**1 — Clone the repository:**
```bash
git clone https://github.com/Webblymedia/onmi-stream-notifications-service.git
cd onmi-stream-notifications-service
```

**2 — Create virtual environment:**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

**3 — Install dependencies:**
```bash
pip install -r requirements.txt
```

**4 — Set up environment variables:**
```bash
cp .env.example .env
# Edit .env with your real values
```

**5 — Run database migrations:**
```bash
alembic upgrade head
```

**6 — Start the service:**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**7 — Open API docs:**
```
http://localhost:8000/docs
```

---

### Docker Setup
```bash
docker-compose up --build
```

This starts:
- Notification Service on port `8000`
- PostgreSQL on port `5432`
- Redis on port `6379`
- Kafka on port `9092`
- Celery worker

---

## Environment Variables

Copy `.env.example` to `.env` and fill in your values:

| Variable | Description | Required |
|----------|-------------|----------|
| `SECRET_KEY` | JWT secret key | ✅ |
| `DATABASE_URL` | PostgreSQL connection URL | ✅ |
| `REDIS_URL` | Redis connection URL | ✅ |
| `KAFKA_BOOTSTRAP_SERVERS` | Kafka broker address | ✅ |
| `SENDGRID_API_KEY` | SendGrid API key | ✅ |
| `TWILIO_ACCOUNT_SID` | Twilio account SID | ✅ |
| `TWILIO_AUTH_TOKEN` | Twilio auth token | ✅ |
| `TWILIO_PHONE_NUMBER` | Twilio phone number | ✅ |
| `FIREBASE_CREDENTIALS_PATH` | Firebase credentials JSON path | ✅ |
| `SMTP_HOST` | SMTP server host | Optional |
| `SMTP_USERNAME` | SMTP username | Optional |
| `SMTP_PASSWORD` | SMTP password | Optional |
| `DEBUG` | Debug mode | Optional |

---

## API Endpoints

Base URL: `http://localhost:8000/api/v1`

### Notifications

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| `POST` | `/notifications/send` | Send a notification | Admin |
| `GET` | `/notifications/` | List user notifications | User |
| `GET` | `/notifications/{id}` | Get a notification | User |
| `PUT` | `/notifications/{id}/read` | Mark as read | User |
| `PUT` | `/notifications/read-all` | Mark all as read | User |

### Preferences

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| `GET` | `/preferences/` | Get user preferences | User |
| `PUT` | `/preferences/` | Update preferences | User |

### System

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health` | Health check |
| `GET` | `/docs` | Swagger UI |
| `GET` | `/` | Service info |

---

## Kafka Events

This service **consumes** the following Kafka events:

| Topic | Event | Action |
|-------|-------|--------|
| `user.events` | `user.registered` | Send welcome email |
| `subscription.events` | `subscription.created` | Send confirmation email |
| `subscription.events` | `subscription.expiring` | Send renewal reminder |
| `payment.events` | `payment.succeeded` | Send receipt email |
| `payment.events` | `payment.failed` | Send failure alert |
| `device.events` | `device.registered` | Send security alert |

---

## Email Templates

| Template | Trigger |
|----------|---------|
| `welcome.html` | New user registration |
| `payment_receipt.html` | Successful payment |
| `payment_failed.html` | Failed payment |
| `subscription_created.html` | New subscription |
| `subscription_expiring.html` | Subscription expiring in 7 days |
| `device_registered.html` | New device registered |

---

## Database

### Tables

| Table | Description |
|-------|-------------|
| `notifications` | Stores all notification records |
| `notification_preferences` | Stores user channel preferences |

### Migrations
```bash
# Create new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

---

## Docker
```bash
# Start all services
docker-compose up --build

# Start in background
docker-compose up -d

# Stop all services
docker-compose down

# View logs
docker-compose logs -f app

# Start Celery worker only
docker-compose up celery_worker
```

---


## Contributing

1. Create a feature branch: `git checkout -b feat/your-feature`
2. Make your changes
3. Commit: `git commit -m "feat: your feature description"`
4. Push: `git push origin feat/your-feature`
5. Open a Pull Request

---

## Contact

- **Project:** ONMI STREAM Platform
- **Service:** Notification Service
- **Version:** 1.0.0
- **Status:** In Development