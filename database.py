import sqlite3
from typing import Optional, Tuple

DB_PATH = "memory.db"

def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def get_random_item() -> Optional[sqlite3.Row]:
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT id, question, answer FROM items ORDER BY RANDOM() LIMIT 1")
        return cur.fetchone()
    finally:
        conn.close()


def get_last_answered_at_ms(item_id: int) -> Optional[int]:
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT answered_at
            FROM attempts
            WHERE item_id = ?
            ORDER BY answered_at DESC
            LIMIT 1
            """,
            (item_id,),
        )
        row = cur.fetchone()
        if row is None:
            return None
        return int(row["answered_at"])
    finally:
        conn.close()


def insert_attempt(
    item_id: int,
    asked_at: int,
    input_started_at: int,
    answered_at: int,
    response_time_ms: int,
    backspace_count: int,
    user_answer: str,
    user_confidence: int,
    user_judge_correct: int,
    auto_correct: int,
    correct_answer_snapshot: str,
    elapsed_since_last_attempt_sec: Optional[int],
) -> None:
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO attempts (
                item_id,
                asked_at,
                input_started_at,
                answered_at,
                response_time_ms,
                backspace_count,
                user_answer,
                user_confidence,
                user_judge_correct,
                auto_correct,
                correct_answer_snapshot,
                elapsed_since_last_attempt_sec
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                item_id,
                asked_at,
                input_started_at,
                answered_at,
                response_time_ms,
                backspace_count,
                user_answer,
                user_confidence,
                user_judge_correct,
                auto_correct,
                correct_answer_snapshot,
                elapsed_since_last_attempt_sec,
            ),
        )
        conn.commit()
    finally:
        conn.close()