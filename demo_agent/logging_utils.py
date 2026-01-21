import json
import os
from datetime import datetime
from typing import Any, Dict

LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")

def ensure_log_dir():
    os.makedirs(LOG_DIR, exist_ok=True)

def new_task_id():
    return datetime.utcnow().strftime("%Y%m%d_%H%M%S_%f")

def log_event(task_id: str, agent: str, payload: Dict[str, Any]):
    ensure_log_dir()
    path = os.path.join(LOG_DIR, f"{task_id}.jsonl")
    event = {"ts": datetime.utcnow().isoformat() + "Z", "task_id": task_id, "agent": agent, **payload}
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False) + "\n")
