
__all__ = (
    "broker",
    "user_registered_publisher",
)

from faststream.nats import NatsBroker

from core.config import settings

broker = NatsBroker(
    str(settings.faststeam_config.nats_url),
)

# user_registered_publisher = broker.publisher(
#     "user-registered"
# )

user_registered_publisher = broker.publisher(
    "users.{user_id}.created"
)
