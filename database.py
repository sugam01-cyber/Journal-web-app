import psycopg2

def get_db_connection():
    conn=psycopg2.connect(host="127.0.0.1",port=5432,user="postgres",password="12345",database="first1")
    #cur=conn.cursor()
    #cur.execute("CREATE TABLE OF NOT EXISTS journal_entries(id SERIAL PRIMARY KEY,title VARCHAR(100),body TEXT );")
    return conn

def init_db():
    cur=get_db_connection().cursor()
    cur.execute("CREATE TABLE IF NOT EXITS journal_entries(id SERIAL PRIMARY KEY,title VARCHAR(100),content TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);")
    get_db_connection().commit()
    get_db_connection().close()

def add_journal_entries(title,column):
    conn=get_db_connection()
    cur=conn.cursor()
    cur.execute("INSERT INTO journal_entries (title , column) VALUES(%s,%s);",(title,column))
    conn.commit()
    cur.close()
    conn.close()

def fetch_journal_entries():
    conn=get_db_connection()
    cur=conn.cursor()
    cur.execute("SELECT id,title,content,created_at FROM journal_entries ORDERED BY created_at DESC;")
    conn.commit()
    cur.close()
    conn.close()


