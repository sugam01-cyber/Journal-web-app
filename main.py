from fastapi import FastAPI
from database import get_db_connection,init_db, add_journal_entries,fetch_journal_entries,delete_journal_entries,specific_journal_entry_fetching
import psycopg2
app=FastAPI()
get_db_connection()
#creating_database_table()
init_db()

@app.post("/add_journal")
def post_data(title,content):
    add_journal_entries(title,content)

@app.get("/fetch_journal")
def read_journal():
    data=fetch_journal_entries()
    return data

@app.delete("/delete_journal/{journal_id}")
def delete_entry(entry_id:int):
    delete_journal_entries(entry_id)

@app.get("/get_specific_journal/{journal_id}")
def get_journal(journal_id:int):
    data1=specific_journal_entry_fetching(journal_id)
    return data1

