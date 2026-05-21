import logging
from email.message import EmailMessage
import aiosmtplib
from core.config import settings

log = logging.getLogger(__name__)

async def send_email(
        body: str,
        /,
        *,
        subject: str,
        recipient: str
):
    admin_email = "admin_56@gmail.com"

    message = EmailMessage()
    message["From"] = admin_email
    message["To"] = recipient
    message["Subject"] = subject
    message.set_content(body)


    await aiosmtplib.send(
        message,
        sender=admin_email,
        recipients=recipient,
        hostname=settings.mail_dev.host,
        port=1025,
    )

