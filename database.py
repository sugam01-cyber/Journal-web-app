import psycopg2
def get_db_connection():
    conn=psycopg2.connect(host="127.0.0.1",port=5432,user="postgres",password="12345",database="first1")
    #cur=conn.cursor()
    #cur.execute("CREATE TABLE OF NOT EXISTS journal_entries(id SERIAL PRIMARY KEY,title VARCHAR(100),body TEXT );")
    return conn

def init_db():
    cur=get_db_connection().cursor()
    cur.execute("CREATE TABLE IF NOT EXITS journal_entries(id SERIAL PRIMARY KEY,title VARCHAR(100),content TEXT);")
    get_db_connection().commit()
    get_db_connection().close()


