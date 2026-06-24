import os
import time
import psycopg2
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_HOST     = os.getenv("DB_HOST", "db")
DB_NAME     = os.getenv("DB_NAME", "todo_db")
DB_USER     = os.getenv("DB_USER", "todo_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "todo_password")
DB_PORT     = os.getenv("DB_PORT", "5432")


def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT,
    )


def init_db():
    for attempt in range(10):
        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id    SERIAL PRIMARY KEY,
                    title TEXT NOT NULL
                );
            """)
            conn.commit()
            cur.close()
            conn.close()
            return
        except Exception as e:
            print(f"Attente de PostgreSQL... ({attempt + 1}/10) : {e}")
            time.sleep(3)
    raise RuntimeError("Impossible de se connecter à PostgreSQL après 10 tentatives.")


init_db()


class TaskIn(BaseModel):
    title: str


@app.get("/tasks")
def get_tasks():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, title FROM tasks ORDER BY id;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return [{"id": r[0], "title": r[1]} for r in rows]


@app.post("/tasks", status_code=201)
def create_task(task: TaskIn):
    if not task.title.strip():
        raise HTTPException(status_code=400, detail="Le titre ne peut pas être vide.")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO tasks (title) VALUES (%s) RETURNING id;", (task.title,))
    new_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return {"id": new_id, "title": task.title}
