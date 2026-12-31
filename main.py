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
    l_email=login_datas.email
    l_password=login_datas.password
    hashing_manager=CryptContext(schemes=["bcrypt"]) #it's the hashing manager
    session_id=secrets.token_urlsafe(32)
    conn=get_db_connection() #initializing the db function for cur and conn stuffs
    cur=conn.cursor()
    cur.execute("SELECT email FROM users WHERE email = %s",(l_email,))
    db_email=cur.fetchone() #fetching the value of above SQL query(none or smth else)
    #cur.execute("SELECT * FROM users WHERE password=%s",(l_password,))
    #db_password=cur.fetchone() #fetches result of above SQL query

    #user_email=cur.fetchone()
    #user_password=cur.execute("SELECT * FROM users WHERE password =%s",(submitted_password,))
    if db_email is None:
        return {"message": "Invalid Credentials"}

    else:
        #cur.execute("SELECT * FROM users WHERE password =%s",(db_password,))
        #user_password=cur.fetchone()   # we get the value of db password
        cur.execute("SELECT password FROM users WHERE email=%s",(db_email,))
        db_password=cur.fetchone()[0]   # this [0] accesses the value inside the tuple ! took 2 hours to figure out
        if hashing_manager.verify(l_password,db_password):
            session_id=secrets.token_urlsafe(32)
            cur.execute("SELECT id FROM users WHERE email=%s",(db_email,))
            user_id=cur.fetchone()
            cur.execute("INSERT INTO session_table(user_id,session_id) VALUES (%s,%s);",(user_id,session_id))
            #response.set_cookie(key="coookie", value=session_id, path="/", httponly=True, samesite="lax")  #sets cookie
            #cur.execute("SELECT user_id FROM users WHERE email=%s ",(db_email,))  #to get email later to check if user_id of this email exists
            #email_foruserid=cur.fetchone()[0]  # stores that email string cuz of []
            cur.execute("SELECT session_id FROM session_table WHERE user_id=%s",(user_id,))   # we already  had user_id so we used that
            checking_sessionid=cur.fetchone()  # conditions of session_id exists or not
            conn.commit()
            cur.close()
            conn.close()
            if checking_sessionid is not  None: # if not exists then return
                return {"message":"Not registered"}
            # if exists then
            else:
                response.set_cookie(key="cookieee",value=session_id,path="/",httponly=True,samesite="lax") #now it sets the cookie hopefully
                return{"message":"You are registered"}




            # it makes cookie and session id every login so now gotta make smth taht checks if theres already one present if not then only make one using conditions ig
            return {"message":"Cookie is set in the browser! "}

        return {"message":"invalid password"}

# note for tomorrow: login should do:
                                    #1. validate and then store session_id in database
                                    #2.set cookie in the browser



 

