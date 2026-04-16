class User:
    def __init__(self, user_id, username, password, name, birth_date, city, phone, email, photo_path=""):
        self.user_id = user_id
        self.username = username
        self.password = password
        self.name = name
        self.birth_date = birth_date
        self.city = city
        self.phone = phone
        self.email = email
        self.photo_path = photo_path   # относительный путь к фото (может быть пустым)

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "username": self.username,
            "password": self.password,
            "name": self.name,
            "birth_date": self.birth_date,
            "city": self.city,
            "phone": self.phone,
            "email": self.email,
            "photo_path": self.photo_path
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["user_id"],
            data["username"],
            data["password"],
            data["name"],
            data["birth_date"],
            data["city"],
            data["phone"],
            data["email"],
            data.get("photo_path", "")
        )