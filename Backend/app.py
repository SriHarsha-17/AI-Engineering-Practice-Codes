from fastapi import FastAPI
from pydantic import BaseModel
import pymysql

app = FastAPI()


def get_db_connection():
    connection = pymysql.connect(host="localhost", user="root", port=3306, password="Harsha1029", database="amazon_db")
    return connection




@app.get ("/")
def index():
    print("Server Running")
    return { "result": "success", "data" : {}, "Message" : "Server Started ok"}


@app.get("/get-llms")
def get_llms():
    return { "result": "success", "message": "ok", "data": ["claude", "openai"]}


## POST Method

class Signup(BaseModel):
    name : str
    email : str
    password : str

@app.post("/signup")
def signup(signup: Signup):
    print(signup.name, signu)
    return { "result": "success", "message": "account created successfully", "data": signup }