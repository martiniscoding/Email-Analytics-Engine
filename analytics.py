from fastapi import FastAPI
from pydantic import BaseModel
from database import db 
import os 
import uuid
import resend 
from dotenv import load_dotenv
load_dotenv()

app=FastAPI()
resend.api_key=os.getenv("resend")
analytics=db["email_analytics"]
class Email(BaseModel):
    url:str
  

@app.post("/send-email")
def send_email(data:Email):
    token = str(uuid.uuid4())
    data={
        "email":"sk4251867@gmail.com",
        "token":token,
        "url":data.url,
        "isOpen":False,
        "open_count":0,

    }
    temp = analytics.insert_one(data)
    resend.Emails.send({
        "from":"onboarding@resend.dev",
        "to":"sk4251867@gmail.com",
        "subject":"testing",
        "html":f"""
            <h1> final email</h1>
            <p>Email analytics testing</p>
            <img
            src="https://achievement-goto-wisconsin-ciao.trycloudflare.com/update/open/{token}"
            width="1"
            height="1"
            />
                """
    })
    
    inserted_doc= analytics.find_one({
        "_id":temp.inserted_id
    })
    if inserted_doc:
        inserted_doc["_id"]= str(inserted_doc["_id"])
    return {
        "message":f"the mail is send to {inserted_doc['email']}"
    }

@app.get("/update/open/{token}")
def update_email(token:str):
    update_email=analytics.update_one({
        "token":token
    }, {
        "$inc":{
        "open_count":1
        },
        "$set": {
        "isOpen":True
    }
    })
    if update_email.modified_count==0:
        return {
            "message":"no email found"
        }
    return {
        "message":"updates"
    }