# memory_manager.py
import json
import os
from datetime import datetime

MEMORY_FILE = "agent_memory.json"

def load_memory():
    """Load agent's past memory (topics, summaries, etc.)"""
    if not os.path.exists(MEMORY_FILE):
        return {"history": []}
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)

def save_memory(memory):
    """Save updated memory to disk"""
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)

def remember(topic, summary):
    """Add new topic + summary to memory"""
    memory = load_memory()
    memory["history"].append({
        "topic": topic,
        "summary": summary,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    save_memory(memory)

def recall_recent(n=5):
    """Recall last N topics"""
    memory = load_memory()
    return memory["history"][-n:]

