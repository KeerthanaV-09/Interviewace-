import sqlite3
from datetime import datetime, timezone
from pathlib import Path


DATABASE_PATH = Path(__file__).with_name("interviewace.db")


def _open_connection():
    """Open SQLite with foreign-key checks enabled."""
    connection = sqlite3.connect(DATABASE_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def _validate_session_id(session_id):
    if type(session_id) is not int or session_id < 1:
        raise ValueError("Session ID must be a positive integer.")


def initialize_database():
    """Create the interview database tables if they do not exist."""
    connection = _open_connection()
    try:
        with connection:
            connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS interview_sessions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    mode TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS chat_messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id INTEGER NOT NULL,
                    role TEXT NOT NULL,
                    content TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (session_id) REFERENCES interview_sessions(id)
                );

                CREATE TABLE IF NOT EXISTS interview_feedback (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id INTEGER NOT NULL,
                    score INTEGER NOT NULL CHECK (score BETWEEN 1 AND 10),
                    feedback TEXT NOT NULL,
                    strengths TEXT NOT NULL,
                    improvements TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (session_id) REFERENCES interview_sessions(id)
                );

                CREATE TABLE IF NOT EXISTS api_session_tokens (
                    session_id INTEGER PRIMARY KEY,
                    token_hash TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (session_id) REFERENCES interview_sessions(id)
                );
                """
            )
    finally:
        connection.close()


def create_session(mode):
    """Create an interview session and return its ID."""
    if not isinstance(mode, str) or not mode.strip():
        raise ValueError("Interview mode must contain text.")

    created_at = datetime.now(timezone.utc).isoformat()
    connection = _open_connection()
    try:
        with connection:
            cursor = connection.execute(
                "INSERT INTO interview_sessions (mode, created_at) VALUES (?, ?)",
                (mode.strip(), created_at),
            )
            return cursor.lastrowid
    finally:
        connection.close()


def save_api_session_token_hash(session_id, token_hash):
    """Save a hashed API token for one session."""
    _validate_session_id(session_id)
    if (
        not isinstance(token_hash, str)
        or len(token_hash) != 64
        or any(character not in "0123456789abcdef" for character in token_hash)
    ):
        raise ValueError("API session token hash is invalid.")

    created_at = datetime.now(timezone.utc).isoformat()
    connection = _open_connection()
    try:
        with connection:
            connection.execute(
                """
                INSERT INTO api_session_tokens (session_id, token_hash, created_at)
                VALUES (?, ?, ?)
                """,
                (session_id, token_hash, created_at),
            )
    except sqlite3.IntegrityError as error:
        raise ValueError(
            "Interview session was not found or already has an API token."
        ) from error
    finally:
        connection.close()


def get_api_session_token_hash(session_id):
    """Return one session's stored API token hash, if it exists."""
    _validate_session_id(session_id)
    connection = _open_connection()
    try:
        row = connection.execute(
            """
            SELECT token_hash
            FROM api_session_tokens
            WHERE session_id = ?
            """,
            (session_id,),
        ).fetchone()
        return row[0] if row is not None else None
    finally:
        connection.close()


def save_message(session_id, role, content):
    """Save a user or assistant message and return its ID."""
    _validate_session_id(session_id)
    if role not in ("user", "assistant"):
        raise ValueError("Message role must be 'user' or 'assistant'.")
    if not isinstance(content, str) or not content.strip():
        raise ValueError("Message content must contain text.")

    created_at = datetime.now(timezone.utc).isoformat()
    connection = _open_connection()
    try:
        with connection:
            cursor = connection.execute(
                """
                INSERT INTO chat_messages (session_id, role, content, created_at)
                VALUES (?, ?, ?, ?)
                """,
                (session_id, role, content.strip(), created_at),
            )
            return cursor.lastrowid
    except sqlite3.IntegrityError as error:
        raise ValueError("Interview session was not found.") from error
    finally:
        connection.close()


def save_report(session_id, score, feedback, strengths, improvements):
    """Save a validated interview evaluation and return its report ID."""
    _validate_session_id(session_id)
    if type(score) is not int or not 1 <= score <= 10:
        raise ValueError("Report score must be an integer from 1 to 10.")

    report_fields = {
        "Feedback": feedback,
        "Strengths": strengths,
        "Improvements": improvements,
    }
    for field, value in report_fields.items():
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field} must contain text.")

    created_at = datetime.now(timezone.utc).isoformat()
    connection = _open_connection()
    try:
        with connection:
            cursor = connection.execute(
                """
                INSERT INTO interview_feedback (
                    session_id, score, feedback, strengths, improvements,
                    created_at
                )
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    session_id,
                    score,
                    feedback.strip(),
                    strengths.strip(),
                    improvements.strip(),
                    created_at,
                ),
            )
            return cursor.lastrowid
    except sqlite3.IntegrityError as error:
        raise ValueError("Interview session was not found.") from error
    finally:
        connection.close()


def get_report(report_id):
    """Return one saved report by ID."""
    if type(report_id) is not int or report_id < 1:
        raise ValueError("Report ID must be a positive integer.")

    connection = _open_connection()
    try:
        row = connection.execute(
            """
            SELECT id, session_id, score, feedback, strengths, improvements,
                   created_at
            FROM interview_feedback
            WHERE id = ?
            """,
            (report_id,),
        ).fetchone()
        if row is None:
            raise ValueError("Interview report was not found.")

        return {
            "id": row[0],
            "session_id": row[1],
            "score": row[2],
            "feedback": row[3],
            "strengths": row[4],
            "improvements": row[5],
            "created_at": row[6],
        }
    finally:
        connection.close()


def get_chat_history(session_id):
    """Return all messages for an existing interview session."""
    _validate_session_id(session_id)
    connection = _open_connection()
    try:
        session = connection.execute(
            "SELECT id FROM interview_sessions WHERE id = ?",
            (session_id,),
        ).fetchone()
        if session is None:
            raise ValueError("Interview session was not found.")

        rows = connection.execute(
            """
            SELECT id, role, content, created_at
            FROM chat_messages
            WHERE session_id = ?
            ORDER BY id
            """,
            (session_id,),
        ).fetchall()
        return [
            {
                "id": row[0],
                "role": row[1],
                "content": row[2],
                "created_at": row[3],
            }
            for row in rows
        ]
    finally:
        connection.close()


def list_sessions():
    """Return saved sessions from newest to oldest."""
    connection = _open_connection()
    try:
        rows = connection.execute(
            """
            SELECT id, mode, created_at
            FROM interview_sessions
            ORDER BY id DESC
            """
        ).fetchall()
        return [
            {"id": row[0], "mode": row[1], "created_at": row[2]}
            for row in rows
        ]
    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()
    print("Database initialized.")
