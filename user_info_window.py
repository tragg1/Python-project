import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os

class UserInfoWindow:
    def __init__(self, parent, current_user, login_entry, password_entry, on_logout):
        self.parent = parent
        self.current_user = current_user
        self.login_entry = login_entry
        self.password_entry = password_entry
        self.on_logout = on_logout

        self.window = tk.Toplevel(parent)
        self.window.title(f" {self.current_user.name} - ✯ НАШ ТОВАРИЩ! ✯")
        self.window.geometry("700x650")
        self.window.resizable(False, False)
        self.window.configure(bg='#1a1a2e')

        self._create_widgets()

    def _create_widgets(self):
        top_frame = tk.Frame(self.window, bg='#10790c', height=120)
        top_frame.pack(fill='x')
        top_frame.pack_propagate(False)

        tk.Label(top_frame, text=f"✯ ДОБРО ПОЖАЛОВАТЬ, ТОВАРИЩ {self.current_user.name}! ✯",
                font=("Impact", 18, "bold"), bg='#10790c', fg='#ff002b').pack(pady=35)

        data_frame = tk.Frame(self.window, bg='#10790c', relief='groove', bd=2)
        data_frame.pack(pady=20, padx=40, fill='both', expand=True)

        # Левая часть – фото
        photo_frame = tk.Frame(data_frame, bg='#10790c')
        photo_frame.pack(side='left', padx=20, pady=20, fill='both', expand=True)

        # Пытаемся найти фото в папке пользователя
        user_folder = os.path.join("data", "users", str(self.current_user.user_id))
        photo_path = None
        if os.path.exists(user_folder):
            for f in os.listdir(user_folder):
                if f.lower().startswith("photo") and f.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
                    photo_path = os.path.join(user_folder, f)
                    break

        if photo_path and os.path.exists(photo_path):
            try:
                img = Image.open(photo_path)
                img = img.resize((200, 200), Image.Resampling.LANCZOS)
                self.photo_img = ImageTk.PhotoImage(img)
                lbl_photo = tk.Label(photo_frame, image=self.photo_img, bg='#10790c')
                lbl_photo.pack()
            except Exception as e:
                tk.Label(photo_frame, text="[Фото повреждено]", font=("Arial", 10),
                         bg='#10790c', fg='white').pack()
        else:
            tk.Label(photo_frame, text="📷 Фото отсутствует", font=("Arial", 12, "bold"),
                     bg='#10790c', fg='white').pack(pady=80)

        # Правая часть – данные
        info_frame = tk.Frame(data_frame, bg='#10790c')
        info_frame.pack(side='right', padx=20, pady=20, fill='both', expand=True)

        tk.Label(info_frame, text="📋 ДОСЬЕ 📋",
                font=("Arial", 14, "bold"), bg='#10790c', fg='#ff002b').pack(pady=10)

        user_data = [
            ("🆔  ID:", self.current_user.user_id),
            ("👤  ПСЕВДОНИМ:", self.current_user.name),
            ("📅 ДАТА РОЖДЕНИЯ:", self.current_user.birth_date),
            ("🏙️ ПРОЖИВАНИЕ:", self.current_user.city),
            ("📞 ТЕЛЕФОН:", self.current_user.phone),
            ("📧 EMAIL:", self.current_user.email)
        ]

        for label, value in user_data:
            row_frame = tk.Frame(info_frame, bg='#10790c')
            row_frame.pack(fill='x', pady=8)

            tk.Label(row_frame, text=label, font=("Arial", 11, "bold"),
                    bg='#10790c', fg='#ff002b', width=18, anchor='w').pack(side='left')

            tk.Label(row_frame, text=value, font=("Arial", 11),
                    bg='#10790c', fg='white').pack(side='left', padx=10)

        # Кнопка выхода
        tk.Button(self.window, text="🚪 ВЫХОД ИЗ ПАРТИИ 🚪",
                 font=("Arial", 12),
                 command=self._logout,
                 bg='#10790c', fg='#ff002b',
                 width=20, height=1, cursor='hand2',
                 relief='flat', bd=0).pack(pady=20)

    def _logout(self):
        if messagebox.askyesno("ВЫХОД", "ТОЧНО ВЫХОДИТЕ ИЗ ПАРТИИ, ТОВАРИЩ?"):
            self.window.destroy()
            self.on_logout()
            self.login_entry.delete(0, tk.END)
            self.password_entry.delete(0, tk.END)
            self.login_entry.focus()