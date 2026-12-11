"""Create an agent account from the terminal.

Usage:
    uv run python -m app.create_agent agent@example.com a-good-password
"""

import sys

from app.services import auth as auth_service

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: uv run python -m app.create_agent <email> <password>")
        sys.exit(1)
    user = auth_service.register(sys.argv[1], sys.argv[2], role="agent")
    print(f"Agent created: {user.email} (id {user.id})")
