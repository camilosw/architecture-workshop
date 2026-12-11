"""Business logic for users: register, log in, and check tokens.

Two important ideas:

1. HASHING passwords. We never save the real password. We save a "hash":
   a scrambled version that can't be turned back into the password. To check
   a login we hash what the user typed and compare the hashes.

2. TOKENS (JWT). After a successful login we give the user a signed "ticket"
   (a JWT). The browser sends it with every request in the header
   "Authorization: Bearer <token>". The signature (made with SECRET_KEY)
   proves that WE created it, so nobody can fake or modify it.
"""

from datetime import datetime, timedelta, timezone

import jwt
from pwdlib import PasswordHash
from pwdlib.hashers.bcrypt import BcryptHasher

from app.config import ACCESS_TOKEN_EXPIRE_MINUTES, SECRET_KEY
from app.models import User
from app.repositories import users as user_repository

password_hash = PasswordHash((BcryptHasher(),))  # bcrypt: a slow hash, on purpose
ALGORITHM = "HS256"


# --- Passwords ---

def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(password: str, hashed: str) -> bool:
    return password_hash.verify(password, hashed)


# --- Tokens ---

def create_access_token(user: User) -> str:
    expires = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    data = {"sub": str(user.id), "role": user.role, "exp": expires}
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)


def get_user_from_token(token: str):
    """Returns the user of a valid token, or None if the token is invalid or expired."""
    try:
        data = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.InvalidTokenError:
        return None
    return user_repository.get_by_id(int(data["sub"]))


# --- Register and log in ---

def register(email: str, password: str, role: str = "tenant"):
    email = email.strip().lower()
    if "@" not in email:
        raise ValueError("Please enter a valid email.")
    if len(password) < 8:
        raise ValueError("The password must have at least 8 characters.")
    if user_repository.get_by_email(email) is not None:
        raise ValueError("There is already an account with this email.")

    user = User(email=email, hashed_password=hash_password(password), role=role)
    return user_repository.add(user)


def login(email: str, password: str):
    """Returns a token if email and password are correct, otherwise None."""
    user = user_repository.get_by_email(email.strip().lower())
    if user is None or not verify_password(password, user.hashed_password):
        return None  # same answer in both cases: don't reveal which emails exist
    return create_access_token(user)
