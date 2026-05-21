import logging

from fastapi import FastAPI

from fastapi import Request, Response
from typing import Callable, Awaitable
from time import perf_counter
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.middleware.base import RequestResponseEndpoint
from requests_count_middleware import requset_count_middleware

ALLOW_ORIGINS = [
    "http://localhost:5",
]

log = logging.getLogger(__name__)

type ann_for_call_next = Callable[[Request], Awaitable[Response]]


async def count_workflow_time(
    request: Request,
    call_next: ann_for_call_next,
):
    start_time = perf_counter()
    response = await call_next(request)
    result_time = perf_counter() - start_time
    response.headers["X-Result_Time"] = f"{result_time:.5f}"
    log.critical("Process-Time %s", result_time)
    return response


class ProcessClassMiddleware(BaseHTTPMiddleware):

    def __init__(self, *args, process_time_header_name: str, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.process_time_header_name = process_time_header_name


    async def dispatch(
        self,
        request: Request,
        call_next: ann_for_call_next,
    ) -> Response:
        start_time = perf_counter()
        response = await call_next(request)
        result_time = perf_counter() - start_time
        response.headers[self.process_time_header_name] = f"{result_time:.5f}"
        log.critical("Process-Time %s", result_time)
        return response


def register_middlewares(app: FastAPI) -> None:
    @app.middleware("http")
    async def log_new_requests(
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ):
        log.info(
            "New request %s contains method %s",
            request.url,
            request.method,
        )
        return await call_next(request)

    app.middleware("http")(count_workflow_time)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=ALLOW_ORIGINS,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.add_middleware(
        ProcessClassMiddleware,
        process_time_header_name="X-Time"
    )
    app.add_middleware(
        BaseHTTPMiddleware,
        dispatch=requset_count_middleware,
    )

# http OPTIONS http://localhost:5/api/v1/auth/login Origin:http://localhost:5 Access-Control-Request-Method:POST
