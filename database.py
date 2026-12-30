import psycopg2
from pydantic import BaseModel
from schemas import reg_format,session_id


class Entry1(BaseModel):
    title:str
    content:str


def get_db_connection():  #initializes connection function to Postgres database
    return psycopg2.connect(host="127.0.0.1",port=5432,user="postgres",password="12345",database="first1")


def init_db(): # creates journal entries table if it wasn't created already
    conn=get_db_connection()  #saving function to variable to work on same sessions not multiple
    cur=conn.cursor()

    cur.execute("CREATE TABLE IF NOT EXISTS users(id SERIAL PRIMARY KEY ,user_name TEXT,email TEXT,password TEXT);")
    cur.execute("CREATE TABLE IF NOT EXISTS journal_entries(user_id INTEGER  REFERENCES users(user_id),id SERIAL PRIMARY KEY,title VARCHAR(100),content TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);")
    cur.execute("CREATE TABLE IF NOT EXISTS session_table(session_id TEXT NOT NULL ,user_id INTEGER  REFERENCES users(id));")
    conn.commit()
    cur.close()
    conn.close()

def add_journal_entries(entry:Entry1): #adds journal entries sent from user
    conn=get_db_connection()
    cur=conn.cursor()
    cur.execute("INSERT INTO journal_entries (title , content) VALUES(%s,%s);",(entry.title,entry.content))
    conn.commit()
    cur.close()
    conn.close()

def fetch_journal_entries():# gets all entries to present to user
    conn=get_db_connection()
    cur=conn.cursor()
    cur.execute("SELECT id,title,content,created_at FROM journal_entries ORDER BY created_at DESC;")
    rows=cur.fetchall()
    conn.commit()
    cur.close()
    conn.close()
    return rows

def delete_journal_entries(entry_number): #deletes selected entries
    conn=get_db_connection()
    cur=conn.cursor()
    cur.execute("DELETE FROM journal_entries WHERE id=%s ;",(entry_number,))
    conn.commit()
    cur.close()
    conn.close()

def specific_journal_entry_fetching(journal_id):# gets selected entries to present to user
    conn=get_db_connection()
    cur=conn.cursor()
    cur.execute("SELECT id,title,content,created_at FROM journal_entries WHERE id=%s ;",(journal_id,))
    specific_data=cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return specific_data

def delete_all_entries():
    conn=get_db_connection()
    cur=conn.cursor()
    cur.execute("TRUNCATE TABLE journal_entries;")
    conn.commit()
    cur.close()
    conn.close()

def add_userdetails(datas:reg_format):
    conn=get_db_connection()
    cur=conn.cursor()
    cur.execute("INSERT INTO users(user_name,email,password) VALUES(%s, %s, %s);",(datas.username,datas.email,datas.password))
    conn.commit()
    cur.close()
    conn.close()


def whether_exists(submitted_email):
    conn=get_db_connection()
    cur=conn.cursor()
    cur.execute("SELECT * FROM users WHERE email = submitted_email;")