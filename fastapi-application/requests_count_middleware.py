from collections import defaultdict
from dataclasses import dataclass, field
from typing import Awaitable
from typing import Callable

from fastapi import Request, Response

type ann_for_call_next = Callable[[Request], Awaitable[Response]]

@dataclass
class PathCounts:
    count: int = 0
    status_codes_traffic: defaultdict[int, int] = field(
        default_factory=lambda: defaultdict(int)
    )


class RequestCountMiddleware:

    def __init__(self):
        self.counts = defaultdict[str, PathCounts](PathCounts)

    async def __call__(
        self,
        request: Request,
        call_next: ann_for_call_next
    ):
        path = request.url.path
        self.counts[path].count += 1
        try:
            response = await call_next(request)
        except Exception:
            self.counts[path].status_codes_traffic[555] += 1
            raise
        self.counts[path].status_codes_traffic[response.status_code] += 1
        return response

requset_count_middleware = RequestCountMiddleware()