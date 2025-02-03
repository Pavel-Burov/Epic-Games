import os


class Config:
    # Flask configuration
    SECRET_KEY = 'a_very_strong_secret_key_1234567890!@#$%^&*()'
    SESSION_TYPE = 'filesystem'
    UPLOAD_FOLDER = 'static'

    # Database configuration
    DB_CONFIG = {
        "user": "postgres",
        "password": "password",
        "database": "database",
        "host": "localhost",
        "port": 5432
    }

    # Redis configuration
    REDIS_CONFIG = {
        "host": "localhost",
        "port": 6379,
        "db": 0
    }

    # Rate limiting
    RATELIMIT_DEFAULT = "200 per day"
    RATELIMIT_STORAGE_URL = "memory://"

    # Logging
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    LOG_LEVEL = 'INFO'


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False
    # В продакшене следует использовать более безопасные настройки
    RATELIMIT_DEFAULT = "100 per day"


# Выбор конфигурации на основе переменной окружения
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}


def get_config():
    """Get configuration class based on environment"""
    env = os.getenv('FLASK_ENV', 'default')
    return config[env]
