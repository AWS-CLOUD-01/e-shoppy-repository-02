import sqlite3

# Connect to database
conn = sqlite3.connect("company.db")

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
