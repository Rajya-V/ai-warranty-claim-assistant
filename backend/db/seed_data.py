from db.database import get_db

db = get_db()
cur = db.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS devices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    brand TEXT,
    model TEXT,
    serial_number TEXT UNIQUE,
    purchase_date TEXT,
    warranty_months INTEGER
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS claims (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id INTEGER,
    issue_description TEXT,
    claim_status TEXT,
    created_at TEXT
)
""")

cur.execute("""
INSERT OR IGNORE INTO devices
(brand, model, serial_number, purchase_date, warranty_months)
VALUES
('Samsung', 'Galaxy S22', 'SAM12345', '2025-12-27', 12),
('Apple', 'iPhone 13', 'APL67890', '2023-03-15', 12)
""")
cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")


db.commit()
db.close()

print("Database initialized")
