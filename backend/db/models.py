from db.database import get_db
from datetime import datetime, timedelta
import uuid


# ---------------- DEVICES ---------------- #
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "warranty.db")

def get_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def get_device_by_serial(serial):
    db = get_db()
    cur = db.cursor()
    cur.execute(
        "SELECT * FROM devices WHERE serial_number = ?",
        (serial,)
    )
    device = cur.fetchone()
    db.close()
    return device


def is_warranty_valid(device):
    purchase_date = datetime.strptime(
        device["purchase_date"], "%Y-%m-%d"
    )
    months = device["warranty_months"]

    expiry = purchase_date + timedelta(days=months * 30)
    return datetime.utcnow() <= expiry


# ---------------- CLAIMS ---------------- #

def create_claim(device_id, issue):
    db = get_db()
    cur = db.cursor()

    claim_id = f"CLM-{uuid.uuid4().hex[:8].upper()}"
    created_at = datetime.utcnow().isoformat()

    cur.execute("""
        INSERT INTO claims (device_id, issue_description, claim_status, created_at)
        VALUES (?, ?, ?, ?)
    """, (device_id, issue, "PENDING", created_at))

    db.commit()
    db.close()

    return claim_id  # ✅ CRITICAL


def get_all_claims():
    db = get_db()
    cur = db.cursor()

    cur.execute("""
        SELECT
            claims.id,
            claims.issue_description,
            claims.claim_status,
            claims.created_at,
            devices.brand,
            devices.model,
            devices.serial_number
        FROM claims
        JOIN devices ON claims.device_id = devices.id
        ORDER BY claims.created_at DESC
    """)

    rows = cur.fetchall()
    db.close()

    return [dict(row) for row in rows]


def update_claim_status(claim_id, status):
    db = get_db()
    cur = db.cursor()

    cur.execute("""
        UPDATE claims
        SET claim_status = ?
        WHERE id = ?
    """, (status, claim_id))

    db.commit()
    db.close()
from utils.auth import hash_password, verify_password

def create_user(email, password, role="user"):
    db = get_db()
    cur = db.cursor()
    cur.execute("""
        INSERT INTO users (email, password, role)
        VALUES (?, ?, ?)
    """, (email, hash_password(password), role))
    db.commit()
    db.close()

def get_user_by_email(email):
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM users WHERE email = ?", (email,))
    user = cur.fetchone()
    db.close()
    return user
def create_claim(device_id, issue_text):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO claims (device_id, issue_description, claim_status)
        VALUES (?, ?, ?)
        """,
        (device_id, issue_text, "PENDING")
    )

    claim_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return claim_id

def get_claim_by_id(claim_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, device_id, issue_description, claim_status, created_at
        FROM claims
        WHERE id = ?
        """,
        (claim_id,)
    )

    row = cursor.fetchone()
    conn.close()

    if not row:
        return None

    return {
        "id": row[0],
        "device_id": row[1],
        "issue": row[2],          # normalized name for API
        "claim_status": row[3],
        "created_at": row[4]
    }



