import psycopg2
conn=psycopg2.connect(host="127.0.0.1",port=5432,user="postgres",password="12345",database="first1")
cur=conn.cursor()
cur.execute(

)