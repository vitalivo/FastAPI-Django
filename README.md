# FastAPI-Django Auth Microservice

🎯 Микросервис для управления пользователями и событиями регистрации, построенный на FastAPI, PostgreSQL и Kafka.

## 📦 Стек технологий

- FastAPI
- PostgreSQL
- Alembic
- Kafka (Bitnami 3.3.2 + Zookeeper)
- Docker & Docker Compose

## 🚀 Запуск проекта

```bash
docker compose up -d --build

## ✅ Kafka тест пройден

```bash
python3 tests/kafka_test.py
# Output:
Received: {"test": "ping"}