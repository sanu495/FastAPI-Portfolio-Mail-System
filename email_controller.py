from fastapi import APIRouter, BackgroundTasks, Form, Request
from Utilities.Function_mail import send_email, form_email
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import os

router = APIRouter()

# Jinja for Homepage run in HTML Form 

templates = Jinja2Templates(directory="templates")

# Home Page

@router.get("/", response_class=HTMLResponse)
def Home(request:Request):
    return templates.TemplateResponse("Form.html", {"request":request})


# File Path

Base_DIR = os.path.dirname(os.path.abspath(__file__))

file_path = os.path.join(Base_DIR, "templates", "Sanoop.pdf")


# Email Controller

@router.post("/contact")
async def contactemail(request:Request, name:str = Form(), phone:int = Form(), email:str = Form(), message:str = Form(), 
                       backgroundtasks:BackgroundTasks = BackgroundTasks()):
    
    Admin_Email = ["sanubae5091@gmail.com"]
    user_name = name.upper()

    body_contact = {"title":"Portfolio Visit",
            "name":user_name,
            "phone":phone,
            "email":email,
            "message_contact":message}
    
    backgroundtasks.add_task(form_email, subject = f"You Got a Message From {user_name} -  Maybe a Interview call",
                             email_to = Admin_Email,
                             data = body_contact)
    
    body = {"title":"Good To see you",
            "name":user_name,
            "message_to":"I will Contact you"}
    
    if all ([name,phone,email,message]):
    
        backgroundtasks.add_task(send_email, subject = f"Thank you For Consider My Portfolio {user_name}",
                                 email_to = [email],
                                 data = body,
                                 file = file_path
                                 )
    
    return templates.TemplateResponse("Thankyou.html", {"request":request})







