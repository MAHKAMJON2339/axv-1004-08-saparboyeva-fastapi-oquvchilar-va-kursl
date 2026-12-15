# Loyiha: FastAPI O'quvchilar va Kurslar CRUD API (SQLite + Pydantic)
# Muallif: Saparboyeva Munisa Rasul qizi (1004-guruh, 10-sinf)

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
import sqlite3
from app.config import APP_NAME, APP_AUTHOR, DB_PATH

app = FastAPI(title=APP_NAME, version="2.0.0")

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS courses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                mentor TEXT NOT NULL,
                hours INTEGER NOT NULL,
                level TEXT DEFAULT 'Intermediate'
            )
        """)

init_db()

class CourseCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=150)
    mentor: str = Field(..., min_length=2, max_length=100)
    hours: int = Field(..., ge=1, le=500)
    level: str = Field(default="Intermediate")

@app.get("/", response_class=HTMLResponse)
def home():
    return f"<h2>{APP_NAME}</h2><p>Muallif: {APP_AUTHOR}</p><p>Swagger hujjat: <a href='/docs'>/docs</a></p>"

@app.get("/api/courses")
def list_courses():
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute("SELECT id, title, mentor, hours, level FROM courses ORDER BY id DESC").fetchall()
    return [{"id": r[0], "title": r[1], "mentor": r[2], "hours": r[3], "level": r[4]} for r in rows]

@app.post("/api/courses", status_code=201)
def create_course(item: CourseCreate):
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.execute("INSERT INTO courses(title, mentor, hours, level) VALUES (?,?,?,?)",
                           (item.title, item.mentor, item.hours, item.level))
        return {"id": cur.lastrowid, **item.model_dump()}

@app.put("/api/courses/{course_id}")
def update_course(course_id: int, item: CourseCreate):
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.execute("UPDATE courses SET title=?, mentor=?, hours=?, level=? WHERE id=?",
                           (item.title, item.mentor, item.hours, item.level, course_id))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Kurs topilmadi")
    return {"id": course_id, **item.model_dump()}

@app.delete("/api/courses/{course_id}")
def delete_course(course_id: int):
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.execute("DELETE FROM courses WHERE id=?", (course_id,))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Kurs topilmadi")
    return {"deleted": course_id}
