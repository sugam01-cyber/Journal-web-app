from fastapi import FastAPI
from database import get_db_connection,init_db, add_journal_entries,fetch_journal_entries
import psycopg2
app=FastAPI()

@app.post("/post_journal")
def post_data(title:str,content:str):
    get_db_connection()









