from fastapi_mail import MessageSchema, MessageType, FastMail, ConnectionConfig
from typing import Dict, List
import os
from dotenv import load_dotenv

load_dotenv()

# Importing env file values 

class Env:
    MAIL_USERNAME=os.getenv("MAIL_USERNAME")
    MAIL_PASSWORD=os.getenv("MAIL_PASSWORD")
    MAIL_FROM=os.getenv("MAIL_FROM")
    MAIL_PORT=int(os.getenv("MAIL_PORT",587))
    MAIL_FROM_NAME=os.getenv("MAIL_FROM_NAME")
    MAIL_SERVER=os.getenv("MAIL_SERVER")

# Connection

conf = ConnectionConfig(
    MAIL_USERNAME=Env.MAIL_USERNAME,
    MAIL_PASSWORD=Env.MAIL_PASSWORD,
    MAIL_FROM=Env.MAIL_FROM,
    MAIL_PORT=Env.MAIL_PORT,
    MAIL_SERVER=Env.MAIL_SERVER,
    MAIL_FROM_NAME=Env.MAIL_FROM_NAME,
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
    TEMPLATE_FOLDER="templates"
)

fmail = FastMail(conf)

# Sending Email Function

async def send_email(subject:str, email_to:list, data:Dict | List, file:str):
    visitor_message = MessageSchema(
        subject=subject,
        recipients=email_to,
        template_body=data,
        subtype=MessageType.html,
        attachments=[file] if file and os.path.exists(file) else []
    )

    await fmail.send_message(visitor_message, template_name="Thankyou.html")


# Form Message Receiving Email Function

async def form_email(subject:str, email_to:list, data:Dict | List):
    contact_message = MessageSchema(
        subject=subject,
        recipients=email_to,
        template_body=data,
        subtype=MessageType.html
    )

    await fmail.send_message(contact_message, template_name="contact.html")




