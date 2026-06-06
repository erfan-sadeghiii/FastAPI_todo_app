from fastapi_mail import FastMail,MessageSchema,ConnectionConfig
from core.config import Setting
conf = ConnectionConfig(
    MAIL_USERNAME = Setting.MAIL_USERNAME,
    MAIL_PASSWORD = Setting.MAIL_PASSWORD,
    MAIL_FROM = Setting.MAIL_FROM,
    MAIL_PORT = Setting.MAIL_PORT,
    MAIL_SERVER = Setting.MAIL_SERVER,
    MAIL_FROM_NAME = Setting.MAIL_FROM_NAME,
    MAIL_STARTTLS = Setting.MAIL_STARTTLS,
    MAIL_SSL_TLS = Setting.MAIL_SSL_TLS,
    USE_CREDENTIALS = Setting.USE_CREDENTIALS,
)



async def send_mail(subject:str,recipients:list[str],body:str):
    message= MessageSchema(
        subject=subject,
        recipients=recipients,
        body=body,
        subtype="plain"
    )

    fm = FastMail(conf)
    await fm.send_message(message)