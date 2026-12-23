import sqlite3
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "database" / "customer_support.db"

def connect():
    con = sqlite3.connect(DB)
    con.execute("PRAGMA foreign_keys = ON")
    return con

def run(sql, args=()):
    con = connect()
    with con:
        con.execute(sql, args)
    con.close()

def read(sql, args=()):
    con = connect()
    df = pd.read_sql_query(sql, con, params=args)
    con.close()
    return df

def next_id(table, column, prefix):
    n = read(f"SELECT MAX(CAST(SUBSTR({column},{len(prefix)+1}) AS INTEGER)) n FROM {table}").n[0]
    return f"{prefix}{(0 if pd.isna(n) else int(n)) + 1:03d}"

def names(table):
    return read(f"SELECT name FROM {table} ORDER BY rowid").name.tolist()

def all_tickets():
    return read("""SELECT t.*, c.customer_name, c.city, a.agent_name FROM tickets t
        JOIN customers c USING(customer_id) LEFT JOIN agents a USING(agent_id)""")
