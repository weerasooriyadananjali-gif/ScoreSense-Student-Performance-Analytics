"""SQLite storage: one table for students, one for marks."""
import sqlite3
from contextlib import closing
import pandas as pd
from config import SUBJECTS, TERMS

DB = "data/scores.db"

def connect(path=DB):
    con = sqlite3.connect(path)
    con.execute("PRAGMA foreign_keys = ON")
    con.execute("CREATE TABLE IF NOT EXISTS students(id TEXT PRIMARY KEY, name TEXT NOT NULL)")
    con.execute("CREATE TABLE IF NOT EXISTS marks(student_id TEXT REFERENCES students(id) "
                "ON DELETE CASCADE, term TEXT, subject TEXT, mark REAL CHECK(mark BETWEEN 0 AND 100), "
                "PRIMARY KEY(student_id, term, subject))")
    return con

def save(sid, name, marks, path=DB, term="Term 1"):
    if term not in TERMS:
        raise ValueError(f"Term must be one of {TERMS}.")
    """Add a new student or update an existing one."""
    sid, name = str(sid).strip().upper(), str(name).strip()
    if not sid or not name:
        raise ValueError("Student ID and name are required.")
    if any(not 0 <= float(marks[s]) <= 100 for s in SUBJECTS):
        raise ValueError("Marks must be between 0 and 100.")
    with closing(connect(path)) as con, con:
        con.execute("INSERT INTO students VALUES(?,?) ON CONFLICT(id) DO UPDATE SET name=excluded.name", (sid, name))
        con.executemany("INSERT OR REPLACE INTO marks VALUES(?,?,?,?)",
                        [(sid, term, s, float(marks[s])) for s in SUBJECTS])

def delete(sid, path=DB):
    with closing(connect(path)) as con, con:
        con.execute("DELETE FROM students WHERE id=?", (sid,))

def history(path=DB):
    """One row per student per term, oldest term first."""
    with closing(connect(path)) as con:
        df = pd.read_sql("SELECT id, name, term, subject, mark FROM students JOIN marks ON id=student_id", con)
    if df.empty:
        return pd.DataFrame(columns=["id", "name", "term", *SUBJECTS])
    wide = df.pivot(index=["id", "name", "term"], columns="subject", values="mark")
    wide = wide.reindex(columns=SUBJECTS).dropna().reset_index()
    return wide.sort_values(["id", "term"], key=lambda c: c.map(TERMS.index) if c.name == "term" else c)

def load(path=DB):
    """Latest term for each student."""
    return history(path).drop_duplicates("id", keep="last").drop(columns="term").reset_index(drop=True)
