
from fastapi import APIRouter, Depends
from core.config import settings

from requests_count_middleware import requset_count_middleware

router = APIRouter(
    prefix=settings.api_prefix.v1.service,
    tags=["Service"],
)

@router.get("/count_stats")
async def get_requests_counts():
    return {
        path: {
            "count": stat.count,
            "statuses": dict(stat.status_codes_traffic),
        }
        for path, stat in requset_count_middleware.counts.items()
    }


