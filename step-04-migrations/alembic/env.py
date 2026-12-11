"""Alembic configuration: tells Alembic WHERE the database is and WHAT the
tables should look like (our SQLModel models)."""

from logging.config import fileConfig

from alembic import context
from sqlmodel import SQLModel

from app import models  # noqa: F401  (import the models so SQLModel knows them)
from app.database import engine

config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Alembic compares this (our models) with the real database to
# generate migrations automatically ("autogenerate").
target_metadata = SQLModel.metadata


def run_migrations_offline() -> None:
    """Only print the SQL instead of running it (alembic upgrade head --sql)."""
    context.configure(
        url=str(engine.url.render_as_string(hide_password=False)),
        target_metadata=target_metadata,
        literal_binds=True,
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Connect to the database and run the migrations."""
    with engine.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
