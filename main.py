from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,EmailStr,Field

app = FastAPI()

class Reg(BaseModel):
    name: str = Field(min_length = 3)
    email_id: EmailStr
    age : int = Field(default = 21 , ge = 18 , le = 60)

users = {
    "tarun@gmail.com": {"name": "Tarun", "age": 21},
    "rahul@gmail.com": {"name": "Rahul", "age": 22}
}


@app.get("/")
def hello():
    return {"message": "hello"}

@app.post("/mail/",status_code= 201)
def user(data: Reg):

    if data.name.strip().lower() == 'admin':
        raise HTTPException(status_code = 400, detail = "This username is reserved")
    
    if data.email_id in users:
        raise HTTPException(status_code=409 , detail= "the email is already registered")
    users[data.email_id] = data.model_dump()

    return {
        "message": "successful",
        "name" : data.name,
        "email_id": data.email_id,
        "age":data.age
    }

@app.get("/users",status_code= 200)
def get_users():
    return users