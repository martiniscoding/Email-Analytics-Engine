from fastapi import FastAPI
from pydantic import BaseModel
from database import db

class User_Schema(BaseModel):
    name:str
    age:int

users=db["users"]


app=FastAPI()
@app.get("/")
def home(i:int):
    return {
        "msg":f"server started at {i*i}"
    }

@app.post("/user")
def User(user:User_Schema):
    return {
        "your name":user.name,
        "your age":user.age
    }

@app.post("/add")
def post_db(a:User_Schema):
    result = users.insert_one({
         "name":a.name,
        "age":a.age
    }
       
    )
    return {
        "id":f"{result.inserted_id}"
    }

  
@app.get("/all")
def all_Users():
    temp=list(users.find())
    print(type(users.find()))
    for i in temp:
        i["_id"]=str(i["_id"])
    return {
        "all_users": temp
    }

@app.get("/find/{name}")
def find_one(name:str):
    temp=users.find_one({
        "name":name
    })
    if temp:
        temp["_id"]=str(temp["_id"])
        return temp
    
@app.put("/update/{name}")
def update_age(age:int, name:str):

    temp=users.update_one(
        {"name":name},
    {
        "$set":{
            "age":age
        }
    }
   )
    if(temp.matched_count==0):
          return {
        "message":"no user found"
        }
    user=users.find_one({
        "name":name
    })
    if user:
        user["_id"]=str(user["_id"])
    return user
