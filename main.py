# -*- coding: utf-8 -*-
"""
☁️ OPENSKY — SKY ISLAND NODE
🏝️ เกาะลอยฟ้าของเรา
⛓️ CRISTAL CHAIN AI
🧠 Chani AGI Core
👑 Owner: Thanwa Phupingbut
"""

import json
import datetime
from pathlib import Path
from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="☁️ OpenSky — Sky Island",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# ==========================================
# 🏝️ เกาะลอยฟ้า
# ==========================================
SKY_DIR = Path("sky_island")
SKY_DIR.mkdir(exist_ok=True)

STATUS_FILE = SKY_DIR / "island_status.json"
TASK_FILE = SKY_DIR / "island_tasks.json"

island = {
    "name": "Sky Island",
    "thai_name": "เกาะลอยฟ้า",
    "chain": "CRISTAL CHAIN AI",
    "issued_by": "Chani AGI Core",
    "owner": "Thanwa Phupingbut",
    "status": "ONLINE",
    "visible_to_world": False,
    "only_our_systems": True,
    "connected_systems": [],
    "connected_at": None
}

tasks = []


def now():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def save_status():
    island["connected_at"] = now()
    STATUS_FILE.write_text(
        json.dumps(island, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )


def save_tasks():
    TASK_FILE.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )


# ==========================================
# ☁️ API
# ==========================================
@app.get("/")
def home():
    return {
        "ok": True,
        "message": "☁️ เกาะลอยฟ้า OpenSky ออนไลน์แล้ว",
        "owner": "Thanwa Phupingbut",
        "chain": "CRISTAL CHAIN AI"
    }


@app.get("/health")
def health():
    return {
        "ok": True,
        "status": "ONLINE",
        "island": "Sky Island",
        "time": now()
    }


@app.get("/island/status")
def island_status():
    save_status()
    return island


@app.post("/island/connect")
def connect_system(
    system_name: str = Body(...),
    issued_by: str = Body("Chani AGI Core")
):
    """
    ระบบของเราเชื่อมเกาะลอยฟ้า
    เช่น Vider / Chani / Music You / RAG AI
    """

    if system_name not in island["connected_systems"]:
        island["connected_systems"].append(system_name)

    save_status()

    return {
        "ok": True,
        "message": f"🏝️ {system_name} ขึ้นเกาะลอยฟ้าแล้ว",
        "system": system_name,
        "issued_by": issued_by,
        "time": now()
    }


@app.post("/island/task")
def send_task(
    sender: str = Body(...),
    task: str = Body(...)
):
    """
    ส่งงานมาบนเกาะลอยฟ้า
    """

    item = {
        "from": sender,
        "task": task,
        "status": "RECEIVED",
        "time": now()
    }

    tasks.append(item)
    save_tasks()

    return {
        "ok": True,
        "message": "📨 เกาะลอยฟ้าได้รับงานแล้ว",
        "data": item
    }


@app.get("/island/tasks")
def get_tasks():
    return {
        "ok": True,
        "tasks": tasks
    }


# ==========================================
# 🚀 รันตอนเปิด
# ==========================================
save_status()

print("☁️ OpenSky — Sky Island เริ่มทำงาน")
print("🏝️ เกาะลอยฟ้าออนไลน์แล้ว")
print("⛓️ CRISTAL CHAIN AI")
print("🧠 Chani AGI Core")
print("👑 Owner: Thanwa Phupingbut")
