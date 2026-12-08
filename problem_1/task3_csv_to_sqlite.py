# Task 3: Read user info from CSV and insert into SQLite.

import csv
import sqlite3
from pathlib import Path

CSV_PATH = Path(__file__).with_name("users.csv")
DB_PATH = Path(__file__).with_name("users.db")
SCHEMA_PATH = Path(__file__).with_name("schema.sql")

with open(CSV_PATH, mode="r", encoding="utf-8-sig", newline="") as file:
    users = [
        (row["name"].strip(), row["email"].strip().lower())
        for row in csv.DictReader(file)
        if row.get("name") and row.get("email")
    ]

with sqlite3.connect(DB_PATH) as conn:
    conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
    conn.executemany(
        "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
        users,
    )
    for row in conn.execute("SELECT id, name, email FROM users"):
        print(row)