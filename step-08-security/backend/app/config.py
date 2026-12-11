"""Settings read from environment variables (and from the .env file).

Secrets (passwords, keys) must NOT be written in the code, because the code
goes to GitHub. They live in .env, which is in .gitignore.
"""

import os

from dotenv import load_dotenv

load_dotenv()  # reads the .env file, if it exists

DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql+psycopg://workshop:workshop@localhost:5432/step08"
)
SECRET_KEY = os.environ["SECRET_KEY"]  # no default: the app refuses to start without it
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
