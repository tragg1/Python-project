import re
import os
import shutil
from user import User
from json_storage import UserStorage

class AuthLogic:
    def __init__(self):
        self.storage = UserStorage()

    def authenticate(self, username, password):
        users = self.storage.load_users()
        for user_data in users:
            if user_data["username"] == username:
                if user_data["password"] == password:
                    return True, User.from_dict(user_data), "ТОВАРИЩЬ, ЗАХОДИТЕ!"
                else:
                    return False, None, "НЕПРАВИЛЬНЫЙ ПАРОЛЬ!"
        return False, None, "НЕТ ТАКОГО ПОЛЬЗОВАТЕЛЯ!"

    def register_user(self, username, password, name, birth_date, city, phone, email, photo_source_path=""):
        # Валидация
        if len(username) < 3:
            return False, "ПСЕВДОНИМ МИНИМУМ 3 СИМВОЛА!"
        if len(password) < 6:
            return False, "ПАРОЛЬ МИНИМУМ 6 СИМВОЛОВ!"
        if not name:
            return False, "ВВЕДИТЕ ИМЯ!"
        if not re.match(r'^\d{2}\.\d{2}\.\d{4}$', birth_date):
            return False, "ДАТА РОЖДЕНИЯ ДОЛЖНА БЫТЬ В ФОРМАТЕ ДД.ММ.ГГГГ"
        if not city:
            return False, "ВВЕДИТЕ ГОРОД!"
        if not phone:
            return False, "ВВЕДИТЕ ТЕЛЕФОН!"
        if "@" not in email:
            return False, "НЕКОРРЕКТНЫЙ EMAIL!"

        users = self.storage.load_users()
        for user in users:
            if user["username"] == username:
                return False, "ТАКОЙ ПСЕВДОНИМ УЖЕ ЗАНЯТ!"

        # Генерация нового ID
        new_id = self.storage.get_next_id()

        # Создаём папку пользователя
        user_folder = os.path.join("data", "users", str(new_id))
        os.makedirs(user_folder, exist_ok=True)

        # Копируем фото, если оно было выбрано
        photo_saved_path = ""
        if photo_source_path and os.path.exists(photo_source_path):
            ext = os.path.splitext(photo_source_path)[1]
            dest_filename = f"photo{ext}"
            dest_path = os.path.join(user_folder, dest_filename)
            try:
                shutil.copy2(photo_source_path, dest_path)
                photo_saved_path = dest_path   # сохраняем полный путь
            except Exception as e:
                return False, f"Не удалось сохранить фото: {e}"

        # Создаём объект пользователя
        new_user = User(new_id, username, password, name, birth_date, city, phone, email, photo_saved_path)
        self.storage.add_user(new_user.to_dict())
        return True, "РЕГИСТРАЦИЯ УСПЕШНА!"