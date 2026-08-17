from fastapi.security.base import SecurityBase
from fastapi.openapi.models import HTTPBearer
from starlette.requests import Request
from fastapi import HTTPException, status

class MyOAuth2Scheme(SecurityBase):

    OAuth2Error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Authorization header is missing",
        headers={"WWW-Authenticate": "Bearer"},
    )
    bearerError = HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication scheme",
                headers={"WWW-Authenticate": "Bearer"},
    )

    tokenError = HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token missing",
                headers={"WWW-Authenticate": "Bearer"},
    )
    def __init__(self):
        self.model = HTTPBearer(
            scheme="bearer",
            bearerFormat="JWT"
        )
        self.scheme_name = "AccessToken"
        self.model.description = "Enter your Access Token here"
        self.auto_error = True

    async def __call__(self, request: Request):
        authorization = request.headers.get("Authorization")

        if authorization is None:
            raise self.OAuth2Error

        scheme, _, token = authorization.partition(" ")

        if scheme.lower() != "bearer":
            raise self.bearerError

        if not token or not token.strip():
            raise self.tokenError

        return token