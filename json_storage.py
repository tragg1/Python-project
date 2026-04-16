import json
import os

class UserStorage:
    def __init__(self, filename="data/users.json"):
        self.filename = filename
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        os.makedirs(os.path.dirname(self.filename), exist_ok=True)
        if not os.path.exists(self.filename):
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump([], f, ensure_ascii=False, indent=4)

    def load_users(self):
        with open(self.filename, 'r', encoding='utf-8') as f:
            return json.load(f)

    def save_users(self, users):
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(users, f, ensure_ascii=False, indent=4)

    def add_user(self, user_dict):
        users = self.load_users()
        users.append(user_dict)
        self.save_users(users)

    def get_next_id(self):
        """Возвращает следующий доступный ID (максимальный + 1)"""
        users = self.load_users()
        if not users:
            return 1
        max_id = max(user.get("user_id", 0) for user in users)
        return max_id + 1