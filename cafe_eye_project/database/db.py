
import sqlite3

def connect():
    return sqlite3.connect("sales.db")

def init_db():
    conn = connect()
    cur = conn.cursor()
    cur.execute('''
    CREATE TABLE IF NOT EXISTS sales(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item TEXT,
        price REAL
    )
    ''')
    conn.commit()
    conn.close()

def add_sale(item, price):
    conn = connect()
    cur = conn.cursor()
    cur.execute("INSERT INTO sales(item,price) VALUES(?,?)",(item,price))
    conn.commit()
    conn.close()

def get_sales():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM sales")
    data = cur.fetchall()
    conn.close()
    return data
