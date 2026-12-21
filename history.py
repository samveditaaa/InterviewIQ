import sqlite3
from pathlib import Path
from datetime import datetime, timezone

DB = Path(__file__).resolve().parent / 'interviewiq_history.sqlite3'

def init_db():
    with sqlite3.connect(DB) as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            role TEXT NOT NULL,
            question_id TEXT NOT NULL,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            score INTEGER NOT NULL,
            similarity_pct REAL NOT NULL,
            concept_coverage_pct REAL NOT NULL)''')

def save_attempt(role, item, answer, result):
    with sqlite3.connect(DB) as conn:
        conn.execute('''INSERT INTO attempts(created_at,role,question_id,question,answer,score,similarity_pct,concept_coverage_pct)
                     VALUES(?,?,?,?,?,?,?,?)''', (
                         datetime.now(timezone.utc).isoformat(), role, item['id'],item['question'],answer,
                         result['score'],result['similarity_pct'],result['concept_coverage_pct']))

def load_attempts():
    with sqlite3.connect(DB) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute('SELECT * FROM attempts ORDER BY id DESC LIMIT 500')]
