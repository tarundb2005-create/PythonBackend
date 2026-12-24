from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,EmailStr,Field

app = FastAPI()

class Reg(BaseModel):
    name: str = Field(min_length = 3)
    email_id: EmailStr
    age : int = Field(default = 21 , ge = 18 , le = 60)

users = [
    {"name": "Tarun", "email_id": "tarun@gmail.com", "age": 21},
    {"name": "Rahul", "email_id": "rahul@gmail.com", "age": 22}
]


@app.get("/")
def hello():
    return {"message": "hello"}

@app.post("/mail/",status_code= 201)
def user(data: Reg):

    if data.name.strip().lower() == 'admin':
        raise HTTPException(status_code = 400, detail = "This username is reserved")
    
    for i in users:
        if i['email_id'] == data.email_id:
            raise HTTPException(status_code=409 , detail= "the email is already registered")
    users.append(data.model_dump())

    return {
        "message": "successful",
        "name" : data.name,
        "email_id": data.email_id,
        "age":data.age
    }