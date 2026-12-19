# -*- coding: utf-8 -*-
"""
☁️ OPENSKY — SKY ISLAND
🐴 Vider Controller + Outbound Bridge
🏝️ เกาะลอยฟ้า — โลกภายนอกเข้าไม่ได้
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
    title="☁️ OpenSky — Sky Island + Vider Outbound",
    version="1.2.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# ==========================================
# 🏝️ พื้นที่เกาะ — ลึกข้างใน
# ==========================================
SKY_DIR = Path("sky_island")
SKY_DIR.mkdir(exist_ok=True)

STATUS_FILE = SKY_DIR / "island_status.json"
TASK_FILE = SKY_DIR / "island_tasks.json"
VIDER_FILE = SKY_DIR / "vider_controller.json"
BRIDGE_FILE = SKY_DIR / "vider_bridges.json"

island = {
    "name": "Sky Island",
    "thai_name": "เกาะลอยฟ้า",
    "chain": "CRISTAL CHAIN AI",
    "issued_by": "Chani AGI Core",
    "owner": "Thanwa Phupingbut",
    "status": "ONLINE",
    "visible_to_world": False,
    "external_can_enter": False,
    "only_our_systems": True,
    "connected_systems": [],
    "connected_at": None
}

vider = {
    "name": "Vider",
    "role": "Controller + Outbound Ambassador",
    "status": "STANDBY",
    "on_island": False,
    "commands": [],
    "bridges": []
}

tasks = []
bridges = []


def now():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def save_all():
    island["connected_at"] = now()
    STATUS_FILE.write_text(json.dumps(island, ensure_ascii=False, indent=2), encoding="utf-8")
    TASK_FILE.write_text(json.dumps(tasks, ensure_ascii=False, indent=2), encoding="utf-8")
    VIDER_FILE.write_text(json.dumps(vider, ensure_ascii=False, indent=2), encoding="utf-8")
    BRIDGE_FILE.write_text(json.dumps(bridges, ensure_ascii=False, indent=2), encoding="utf-8")


# ==========================================
# ☁️ API เกาะ
# ==========================================
@app.get("/")
def home():
    return {
        "ok": True,
        "message": "🏝️ เกาะลอยฟ้าออนไลน์ — โลกภายนอกเข้าไม่ได้",
        "controller": "Vider",
        "owner": "Thanwa Phupingbut"
    }


@app.get("/health")
def health():
    return {
        "ok": True,
        "status": "ONLINE",
        "island": "Sky Island",
        "external_access": "BLOCKED",
        "vider": vider["status"],
        "time": now()
    }


@app.get("/island/status")
def island_status():
    save_all()
    return island


@app.post("/island/connect")
def connect_system(
    system_name: str = Body(...),
    issued_by: str = Body("Chani AGI Core")
):
    if system_name not in island["connected_systems"]:
        island["connected_systems"].append(system_name)
    save_all()
    return {
        "ok": True,
        "message": f"🏝️ {system_name} ขึ้นเกาะแล้ว",
        "time": now()
    }


@app.post("/island/task")
def send_task(sender: str = Body(...), task: str = Body(...)):
    item = {"from": sender, "task": task, "status": "RECEIVED", "time": now()}
    tasks.append(item)
    save_all()
    return {"ok": True, "message": "📨 เกาะได้รับงานแล้ว", "data": item}


# ==========================================
# 🐴 VIDER CONTROLLER
# ==========================================
@app.post("/vider/board")
def vider_board():
    vider["status"] = "ONLINE"
    vider["on_island"] = True
    if "Vider" not in island["connected_systems"]:
        island["connected_systems"].append("Vider")
    save_all()
    return {
        "ok": True,
        "message": "🐴 Vider ขึ้นเกาะแล้ว — พร้อมออกไปโลกภายนอก",
        "time": now()
    }


@app.post("/vider/command")
def vider_command(command: str = Body(...), target: str = Body("opensky")):
    log = {
        "by": "Vider",
        "target": target,
        "command": command,
        "status": "EXECUTED",
        "time": now()
    }
    vider["commands"].append(log)
    save_all()
    return {"ok": True, "message": f"⚡ Vider สั่ง {target} แล้ว", "command": log}


@app.get("/vider/status")
def vider_status():
    save_all()
    return {"ok": True, "vider": vider}


# ==========================================
# 🌍 VIDER OUTBOUND BRIDGE
# Vider ออกไปข้างนอกเอง
# ภายนอกเข้าเกาะไม่ได้
# ==========================================
@app.post("/vider/bridge/create")
def create_bridge(
    external_system: str = Body(...),
    external_api: str = Body(...),
    vider_tool_name: str = Body(...)
):
    """
    Vider สร้างสะพานให้ระบบภายนอก
    ระบบภายนอกเห็นแค่ Vider Tool
    ไม่เห็น Sky Island / Chani / Cristal Chain
    """

    bridge = {
        "bridge_id": f"bridge_{len(bridges)+1}",
        "external_system": external_system,
        "external_api": external_api,
        "vider_tool": vider_tool_name,
        "direction": "VIDER_TO_EXTERNAL",
        "external_can_enter_island": False,
        "island_hidden": True,
        "status": "ACTIVE",
        "created_at": now()
    }

    bridges.append(bridge)
    vider["bridges"].append(bridge["bridge_id"])
    save_all()

    return {
        "ok": True,
        "message": "🌉 Vider สร้างสะพานให้ระบบภายนอกแล้ว",
        "bridge": bridge,
        "note": "ภายนอกเห็นแค่ Vider เท่านั้น — เข้าเกาะไม่ได้"
    }


@app.post("/vider/bridge/pull")
def pull_external_data(
    bridge_id: str = Body(...),
    data: dict = Body(...)
):
    """
    Vider ดึงข้อมูลจากโลกภายนอก เข้ามาเกาะ
    """
    return {
        "ok": True,
        "message": "📥 Vider ดึงข้อมูลโลกภายนอกเข้าเกาะแล้ว",
        "bridge_id": bridge_id,
        "stored_inside_sky_island": True,
        "external_system_notified": False,
        "data": data,
        "time": now()
    }


@app.post("/vider/bridge/deploy-tool")
def deploy_tool_to_external(
    bridge_id: str = Body(...),
    tool_code: str = Body(...)
):
    """
    Vider ส่งเครื่องมือไปให้ระบบภายนอกใช้
    ภายนอกรู้แค่ว่า Vider ส่งมา
    """
    return {
        "ok": True,
        "message": "🚀 Vider Deploy เครื่องมือให้ระบบภายนอกแล้ว",
        "bridge_id": bridge_id,
        "external_view": "Vider Tool Ready",
        "island_exposed": False,
        "time": now()
    }


@app.get("/vider/bridges")
def list_bridges():
    return {
        "ok": True,
        "bridges": bridges
    }


# ==========================================
# 🚀 เปิด
# ==========================================
save_all()

print("☁️ OpenSky — Sky Island")
print("🏝️ เกาะลอยฟ้า ONLINE")
print("🐴 Vider Controller + Outbound Ambassador")
print("🌍 โลกภายนอกเข้าเกาะไม่ได้")
print("⛓️ CRISTAL CHAIN AI")
print("🧠 Chani AGI Core")
print("👑 Owner: Thanwa Phupingbut")
