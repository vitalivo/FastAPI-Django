import os
from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool
from alembic import context

# Загружаем переменные окружения из .env
from dotenv import load_dotenv
load_dotenv()

# Импортируем Base из модели User
from app.models.user import Base

# Устанавливаем метаданные для Alembic
target_metadata = Base.metadata

# Получаем конфигурацию Alembic
config = context.config

# Настраиваем логирование
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Устанавливаем URL подключения к БД из .env
config.set_main_option("sqlalchemy.url", os.getenv("DATABASE_URL"))

def run_migrations_offline() -> None:
    """Запуск миграций в offline-режиме (без подключения к БД)."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online() -> None:
    """Запуск миграций в online-режиме (с подключением к БД)."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()

# Выбор режима запуска
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()