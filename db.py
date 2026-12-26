import sqlite3
from pathlib import Path

DB = Path(__file__).with_name("pypath.db")


def query(sql, args=()):
    con = sqlite3.connect(DB)
    try:
        with con:
            return con.execute(sql, args).fetchall()
    finally:
        con.close()


query("CREATE TABLE IF NOT EXISTS progress (user TEXT, slug TEXT, PRIMARY KEY (user, slug))")
