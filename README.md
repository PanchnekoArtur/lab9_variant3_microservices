# Лабораторна робота №9

## Тема

Проєктування, реалізація та автоматизоване тестування мікросервісної взаємодії.

## Варіант

**Варіант 3: Користувачі та сповіщення**

Реалізовано два мікросервіси:

1. **User Profile Service** — сервіс профілів користувачів.
2. **Notification Service** — сервіс сповіщень.

Notification Service звертається до User Profile Service, щоб отримати контактні дані користувача перед відправленням повідомлення.

## Персоналізація

Порядковий номер студента: **N = 10**

Використано такі значення:

- `student_id = 10`
- порт User Profile Service: `8010`
- порт Notification Service: `9010`
- початкові ID користувачів: `1001`, `1002`

## Структура проєкту

```text
lab9_variant3_microservices/
├── docker-compose.yml
├── collection.json
├── README.md
├── user_service/
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
├── notification_service/
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
└── .github/
    └── workflows/
        ├── api-tests.yml
        └── python-lint.yml
```

## API User Profile Service

Базова адреса:

```text
http://localhost:8010
```

### GET `/users/{user_id}/contact`

Отримання контактних даних користувача.

Приклад:

```bash
curl http://localhost:8010/users/1001/contact
```

### POST `/users`

Реєстрація нового користувача.

Приклад:

```bash
curl -X POST http://localhost:8010/users \
  -H "Content-Type: application/json" \
  -d '{"name":"Ivan Petrenko","email":"ivan@example.com","phone":"+380991234567"}'
```

## API Notification Service

Базова адреса:

```text
http://localhost:9010
```

### POST `/send-alert`

Відправлення повідомлення користувачу.

Приклад:

```bash
curl -X POST http://localhost:9010/send-alert \
  -H "Content-Type: application/json" \
  -d '{"user_id":1001,"message":"Ваше повідомлення успішно надіслано"}'
```

### GET `/history`

Перегляд історії сповіщень.

Приклад:

```bash
curl http://localhost:9010/history
```

## Запуск через Docker Compose

У корені проєкту виконайте:

```bash
docker compose up -d --build
```

Перевірити запущені контейнери:

```bash
docker ps
```

Зупинити контейнери:

```bash
docker compose down
```

## Запуск тестів Newman

Спочатку встановіть Newman:

```bash
npm install -g newman
```

Потім запустіть тести:

```bash
newman run collection.json
```

## GitHub Actions

У проєкті налаштовано два workflow:

1. `api-tests.yml` — запускає Docker Compose та тести Newman.
2. `python-lint.yml` — перевіряє Python-код за допомогою flake8.

## GitHub Issues для Kanban-дошки

Рекомендовані задачі:

1. Реалізувати User Profile Service.
2. Реалізувати Notification Service.
3. Налаштувати Docker Compose та GitHub Actions.

Для автоматичного закриття задач у Pull Request можна написати:

```text
Resolves #1
```

або:

```text
Fixes #1
```
