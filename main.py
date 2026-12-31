from fastapi import FastAPI, HTTPException,Response,Cookie
from typing import Annotated
from fastapi.middleware.cors import CORSMiddleware
from passlib.context import CryptContext
from pydantic import BaseModel
import secrets
from database import init_db, add_journal_entries, fetch_journal_entries, delete_journal_entries,specific_journal_entry_fetching, delete_all_entries, add_userdetails, get_db_connection
from schemas import reg_format

#session_id=secrets.token_urlsafe(32) # add this in login endpoint not here

class Entry(BaseModel):
    title:str
    content:str

class Cookies(BaseModel):
    model_config={"extra":"forbid"}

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
def login_form(response:Response,login_datas:reg_format,comingcookie_value:Annotated[str |None,Cookie()]=None):  #user should enter spaces in passwords
   #validate first
   login_email=login_datas.email
   login_password=login_datas.password
   conn=get_db_connection()
   cur=conn.cursor()
   cur.execute("SELECT email FROM users WHERE email=%s",(login_email,))
   email_existornot=cur.fetchone()
   if email_existornot is not None:
       cur.execute("SELECT password FROM users WHERE email=%s",(login_email,)) # getting hashed password to verify
       hashed_password=cur.fetchone()[0]
       hashing_manager=CryptContext(schemes=["bcrypt"])
       if hashing_manager.verify(login_password,hashed_password): # this returns true below code execute
           session_id=secrets.token_urlsafe(32)
           cur.execute("SELECT id FROM users WHERE email=%s",(login_email,))
           user_id=cur.fetchone()[0] # get user_id to put the session id alongside it
           cur.execute("SELECT session_id FROM session_table WHERE user_id=%s",(user_id,)) # if user already have a session_id we cant reassign him another
           sessionid_ornot=cur.fetchall()
           if sessionid_ornot is None:
               cur.execute("INSERT INTO session_table(user_id,session_id) VALUES(%s,%s);",(user_id,session_id)) #inserts user_id and session_id session_table
               conn.commit()

           response.set_cookie(key="cookiee",value=session_id,path="/",httponly=True,samesite="lax") # cookie sent hopefully
           return{"message":"Login Successful! "}

       else :
           return {"message":"invalid credentials"}


#todo for tomorrow :  logic to know if users already exists in table or not (login function is buggy in that and registration doesnt even check at all atm)
# so, first fix the login bug then registration one

#TODO FOR TOMORROW: COMPLETE REGISTRATION AND LOGIN LOGIC NO ERROR & ALSO DO ANNOTATED ,DEPENDS AND OTHER SUCH TASKS