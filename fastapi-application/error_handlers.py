import logging

from fastapi import FastAPI, Request, status
from pydantic import ValidationError
from fastapi.responses import ORJSONResponse
from sqlalchemy.exc import DatabaseError

log = logging.getLogger(__name__)
def register_errors_handler(app: FastAPI):
    @app.exception_handler(ValidationError)
    def validation_error(request: Request, exc: ValidationError) -> ORJSONResponse:
        return ORJSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={
                "message": "Unhandled error",
                "error": exc.errors(),
            }
        )

    @app.exception_handler(DatabaseError)
    def database_error(request: Request, exc: DatabaseError) -> ORJSONResponse:
        log.error(
            "Unhandled database error",
            exc_info=exc,

        )
        return ORJSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "message": "Server was broken down.Sorry for that, we are working on it",
            }
        )
