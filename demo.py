import sqlite3
import math

# Connect to database
conn = sqlite3.connect("company-02.db")

# Create cursor
cursor = conn.cursor()

# Create employee table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employee (
    id INTEGER PRIMARY KEY,
    name TEXT,
    salary REAL
)
""")
