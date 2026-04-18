from fastapi_users.authentication import BearerTransport


bearer_transport = BearerTransport(
    # TODO: update this url
    tokenUrl="auth/jwt/login"
)

