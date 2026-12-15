# Loyiha: FastAPI O'quvchilar va Kurslar CRUD API (SQLite + Pydantic)
# Muallif: Saparboyeva Munisa Rasul qizi (1004-guruh, 10-sinf)

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import sqlite3

app = FastAPI(title="Al-Xorazmiy Kurslar CRUD API", version="1.0.0")
DB_PATH = "courses.db"

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS courses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                mentor TEXT NOT NULL,
                hours INTEGER NOT NULL
            )
        """)

init_db()

class CourseIn(BaseModel):
    title: str = Field(..., min_length=3, max_length=120)
    mentor: str = Field(..., min_length=2, max_length=80)
    hours: int = Field(..., ge=1, le=500)

@app.get("/courses")
def list_courses():
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute("SELECT id, title, mentor, hours FROM courses").fetchall()
    return [{"id": r[0], "title": r[1], "mentor": r[2], "hours": r[3]} for r in rows]

@app.post("/courses", status_code=201)
def create_course(course: CourseIn):
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.execute("INSERT INTO courses(title, mentor, hours) VALUES (?, ?, ?)",
                           (course.title, course.mentor, course.hours))
        return {"id": cur.lastrowid, **course.model_dump()}

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.execute("DELETE FROM courses WHERE id = ?", (course_id,))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Kurs topilmadi")
    return {"deleted": course_id}
