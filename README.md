# Epic Games Account System

Система для управления доменами и сбора статистики для инфлюенсеров через Telegram бота.

## Структура проекта

```
.
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── forms.js
│   └── images/
├── templates/
│   ├── auth/
│   │   ├── login.html
│   │   └── verify.html
│   ├── components/
│   │   └── epic_logo.html
│   └── base.html
├── config.py
├── models.py
├── utils.py
├── main.py
├── requirements.txt
└── README.md
```

## Требования

- Python 3.9+
- PostgreSQL
- Redis
- Nginx

## Установка

1. Клонируйте репозиторий:
```bash
git clone <repository-url>
cd epic-games-account-system
```

2. Создайте виртуальное окружение и активируйте его:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

4. Настройте конфигурацию:
- Отредактируйте `config.py` для настройки подключения к базе данных и Redis
- Настройте Nginx для проксирования запросов к Flask-приложению

5. Инициализируйте базу данных:
```bash
python -c "from models import Database; import asyncio; asyncio.run(Database.create_tables())"
```

## Запуск

1. Запустите Redis:
```bash
redis-server
```

2. Запустите приложение через gunicorn:
```bash
gunicorn -w 4 -b 127.0.0.1:5000 main:app
```

3. Настройте и запустите Nginx:
```bash
sudo systemctl restart nginx
```

## Функциональность

- Мультидоменная система для инфлюенсеров
- Система верификации через email
- Сбор статистики посещений и регистраций
- Интеграция с Telegram ботом для управления доменами
- Защита от спама и брутфорса
- Геолокация посетителей

## Безопасность

- Rate limiting для защиты от брутфорса
- Валидация и санитизация пользовательского ввода
- SSL/TLS шифрование
- Защита от XSS-атак
- Безопасное хранение учетных данных

## Лицензия

MIT License 