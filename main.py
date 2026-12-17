from fastapi import FastAPI
from  fastapi.middleware.cors import CORSMiddleware
from database import get_db_connection,init_db, add_journal_entries,fetch_journal_entries,delete_journal_entries,specific_journal_entry_fetching

app=FastAPI()
app.add_middleware(CORSMiddleware,
                   allow_origins=["http://localhost:63342","http://127.0.0.1:5500"],
                   allow_methods=["GET","POST","PUT","DELETE"],
                   allow_headers=["*"],
                   allow_credentials=True)
init_db() #creates the database table if it's not already

@app.post("/add_journal") # posting to database
def post_data(title,content):
    add_journal_entries(title,content)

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

