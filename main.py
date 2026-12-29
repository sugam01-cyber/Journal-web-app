import secrets
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from passlib.context import CryptContext
from pydantic import BaseModel
import json

from database import init_db, add_journal_entries, fetch_journal_entries, delete_journal_entries, \
    specific_journal_entry_fetching, delete_all_entries, add_userdetails
from schemas import reg_format

session_id=secrets.token_urlsafe(32) # add this in login endpoint not here

class Entry(BaseModel):
    title:str
    content:str

app=FastAPI()
app.add_middleware(CORSMiddleware,
                   allow_origins=["http://localhost:63342","http://127.0.0.1:5500"],
                   allow_methods=["GET","POST","PUT","DELETE"],
                   allow_headers=["*"],
                   allow_credentials=True)

init_db() #creates the database table if it's not already

@app.post("/add_journal") # posting to database
def post_data(entry:Entry):
    if not entry.title.strip() or not entry.content.strip():
        raise HTTPException(status_code=404,detail="Title or Content cannot be empty")
    else :
        add_journal_entries(entry)
        return {"message":"Note saved successfully!"}


@app.get("/fetch_journal") #fetching all data from database
def read_journal():
    data=fetch_journal_entries()
    return data


@app.delete("/delete_journal/{journal_id}")# deleting specifics from db
def delete_entry(journal_id:int):
    delete_journal_entries(journal_id)


@app.get("/get_specific_journal/{journal_id}")  #present specific entries not all
def get_journal(journal_id:int):
    data1=specific_journal_entry_fetching(journal_id)
    return data1

@app.delete("/delete_all")
def remove_all():
    delete_all_entries()

@app.post("/registration")
def registration_form(datas:reg_format): # data is expected datas like pass,email,username etc
    hashing_manager=CryptContext(schemes=["bcrypt"])
    hashed_password=hashing_manager.hash(datas.password)
    datas.password=hashed_password
    add_userdetails(datas)






@app.post("/login")
def login_form(login_datas:reg_format):  #user should enter spaces in passwords
    add_userdetails(login_datas)
