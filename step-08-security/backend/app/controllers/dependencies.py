"""get_current_user: a FastAPI "dependency" that protects endpoints.

Any controller function that adds `user: User = Depends(get_current_user)` will:
  1. read the header  "Authorization: Bearer <token>",
  2. ask the auth service who the token belongs to,
  3. answer 401 Unauthorized if there is no valid token.
"""

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.services import auth as auth_service

bearer = HTTPBearer(auto_error=False)  # also adds the "Authorize" button in /docs


def get_current_user(credentials: HTTPAuthorizationCredentials | None = Depends(bearer)):
    if credentials is None:
        raise HTTPException(status_code=401, detail="Not logged in")
    user = auth_service.get_user_from_token(credentials.credentials)
    if user is None:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return user
