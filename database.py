import json
import sqlite3
from datetime import datetime
from typing import Any, Dict, List, Optional
from config import DB_PATH


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS claims (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                claim_ref TEXT UNIQUE NOT NULL,
                patient_alias TEXT NOT NULL,
                insurer_name TEXT,
                hospital_name TEXT,
                review_date TEXT NOT NULL,
                status TEXT NOT NULL,
                docs_count INTEGER DEFAULT 0,
                summary_json TEXT,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS appeals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                claim_ref TEXT NOT NULL,
                insurer_name TEXT,
                rejection_reason TEXT,
                letter_text TEXT NOT NULL,
                approved_by_human INTEGER DEFAULT 0,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def save_claim(
    claim_ref: str,
    patient_alias: str,
    insurer_name: str,
    hospital_name: str,
    status: str,
    docs_count: int,
    summary_data: Dict[str, Any],
) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO claims (
                claim_ref, patient_alias, insurer_name, hospital_name,
                review_date, status, docs_count, summary_json, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(claim_ref) DO UPDATE SET
                patient_alias=excluded.patient_alias,
                insurer_name=excluded.insurer_name,
                hospital_name=excluded.hospital_name,
                review_date=excluded.review_date,
                status=excluded.status,
                docs_count=excluded.docs_count,
                summary_json=excluded.summary_json
            """,
            (
                claim_ref,
                patient_alias,
                insurer_name,
                hospital_name,
                now[:10],
                status,
                docs_count,
                json.dumps(summary_data, ensure_ascii=False),
                now,
            ),
        )
        conn.commit()


def get_all_claims() -> List[Dict[str, Any]]:
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM claims ORDER BY id DESC").fetchall()
    result = []
    for r in rows:
        item = dict(r)
        try:
            item["summary"] = json.loads(item["summary_json"]) if item["summary_json"] else {}
        except json.JSONDecodeError:
            item["summary"] = {}
        result.append(item)
    return result


def get_claim_by_ref(claim_ref: str) -> Optional[Dict[str, Any]]:
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM claims WHERE claim_ref = ?", (claim_ref,)).fetchone()
    if not row:
        return None
    item = dict(row)
    item["summary"] = json.loads(item["summary_json"]) if item["summary_json"] else {}
    return item


def delete_claim(claim_ref: str) -> None:
    with get_connection() as conn:
        conn.execute("DELETE FROM claims WHERE claim_ref = ?", (claim_ref,))
        conn.execute("DELETE FROM appeals WHERE claim_ref = ?", (claim_ref,))
        conn.commit()


def save_appeal(
    claim_ref: str,
    insurer_name: str,
    rejection_reason: str,
    letter_text: str,
    approved_by_human: bool = False,
) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO appeals (
                claim_ref, insurer_name, rejection_reason, letter_text, approved_by_human, created_at
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            (claim_ref, insurer_name, rejection_reason, letter_text, int(approved_by_human), now),
        )
        conn.commit()


def get_dashboard_stats() -> Dict[str, Any]:
    claims = get_all_claims()
    total = len(claims)
    attention = sum(1 for c in claims if c["status"] in ("Needs Attention", "Action Required", "Denied"))
    docs_checked = sum(int(c.get("docs_count") or 0) for c in claims)
    return {
        "total_claims": total,
        "needs_attention": attention,
        "docs_checked": docs_checked,
        "recent_claims": claims[:5],
    }
