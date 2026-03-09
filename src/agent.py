import json
import os


class ApexAgent:
    def __init__(self, name="Apex"):
        self.name = name
        self.memory_path = "data/memory.json"
        self._init_storage()
        self.memory = self._load_memory()
        print(f"🚀 {self.name}: The system has been activated. Memory is full")

    def _init_storage(self):
        if not os.path.exists('data'):
            os.makedirs('data')

    def _load_memory(self):
        if os.path.exists(self.memory_path):
            try:
                with open(self.memory_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    if isinstance(data, dict) and "seen_links" in data:
                        return data
            except (json.JSONDecodeError, Exception) as e:
                print(f"❌ The memory file is corrupted: {e}")
        return {"seen_links": []}
        
    def save_memory(self):
        try:
            with open(self.memory_path, 'w', encoding='utf-8') as f:
                json.dump(self.memory, f, indent=4, ensure_ascii=False)
            print(f" {self.name}: Memory refreshed.")
        except Exception as e:
            print(f"❌ Storage error: {e}")
