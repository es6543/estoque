import psycopg2

def conectar():
    conn = psycopg2.connect(
        host="localhost",
        database="meubanco",
        user="postgres",
        password="ellen8907",
        port="5432"
    )
    return conn
