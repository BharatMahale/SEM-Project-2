import json
import os

MEMORY_FILE = "memory.json"


class MemoryManager:
    def __init__(self):
        if not os.path.exists(MEMORY_FILE):
            with open(MEMORY_FILE, "w") as f:
                json.dump([], f)

    def save_conversation(self, user, jarvis):
        data = self.get_all()

        data.append({
            "user": user,
            "jarvis": jarvis
        })

        with open(MEMORY_FILE, "w") as f:
            json.dump(data[-20:], f)  # keep last 20

    def get_all(self):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)

    def get_recent_context(self, limit=5):
        data = self.get_all()
        return data[-limit:]