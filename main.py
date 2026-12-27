from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,EmailStr,Field

app = FastAPI()

class Reg(BaseModel):
    name: str = Field(min_length = 3)
    email_id: EmailStr
    age : int = Field(default = 18 , ge = 18 , le = 60)

class AgeUpdate(BaseModel):
    age : int = Field(ge = 18 , le = 60)

class UserUpdate(BaseModel):
    name: str = Field(min_length = 3)
    age : int = Field( le = 60 , ge = 18)
class UserDel(BaseModel):
    email_id: EmailStr


users = {
    "tarun@gmail.com": {"name": "Tarun", "age": 21},
    "rahul@gmail.com": {"name": "Rahul", "age": 22},
    "arun@gmail.com": {"name": "Arun", "age": 25}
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

@app.get("/users/{email_id}")
def get_details(email_id):
    if email_id not in users:
        raise HTTPException(status_code = 404 , detail = "Not Found")
    return users[email_id]

@app.patch("/users/{email_id}")
def updateAge(email_id : EmailStr, data:AgeUpdate):
    if email_id not in users:
        raise HTTPException(status_code=404 , detail = "Not found")
    users[email_id]["age"] = data.age
    return users[email_id]

@app.put("/users/{email_id}",status_code = 200)
def updateUser(email_id : EmailStr , data:UserUpdate):
    if email_id not in users:
        raise HTTPException(status_code = 404 , detail = "Not Found")
    if data.name.strip().lower() == 'admin':
        raise HTTPException(status_code = 400 , detail = "the user name is reserved")
    users[email_id] = data.model_dump()
    return users[email_id]

@app.delete("/users/{email_id}",status_code=200)
def delUser(email_id : EmailStr):
    if email_id not in users:
        raise HTTPException(status_code= 404 , detail = "Not Found")
    users.pop(email_id)
    return {
        "message" : "user deleted successfully"
        }
@app.get("/users")
def getage(age:int | None = None):
    if age is None:
        return users

    return{
        email_id:details
        for email_id , details in users.items()
        if details['age'] >= age
        
    }

