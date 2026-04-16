import tkinter as tk
from tkinter import messagebox, filedialog
import os
import time

def show_registration_window(parent, auth_logic):
    reg_window = tk.Toplevel(parent)
    reg_window.title("Запись в Партию")
    reg_window.geometry("900x850")
    reg_window.resizable(False, False)
    reg_window.configure(bg="#10790c")

    tk.Label(reg_window, text="🏳 СТАТЬ НАШИМ ТОВАРИЩЕМ 🏳",
             font=("Impact", 20, "bold"), bg="#10790c", fg="#ff002b").pack(pady=20)

    canvas = tk.Canvas(reg_window, bg="#10790c", highlightthickness=0)
    scrollbar = tk.Scrollbar(reg_window, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="#10790c")

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    fields = {
        'username': ('🏷️ ПСЕВДОНИМ:', 'минимум 3 символа'),
        'password': ('🤫 ПАРОЛЬ:', 'минимум 6 символов'),
        'name': ('👤 ИМЯ:', ""),
        'birth_date': ('📅 ДАТА РОЖДЕНИЯ:', 'ДД.ММ.ГГГГ'),
        'city': ('🏙️ МЕСТО РОЖДЕНИЯ:', ""),
        'phone': ('📞 НОМЕР ТЕЛЕФОНА:', 'на какой звонить'),
        'email': ('📧 ЭЛЕКТРОННАЯ ПОЧТА:', 'куда спам слать')
    }

    entries = {}
    photo_source_var = tk.StringVar(value="")

    for key, (label, hint) in fields.items():
        frame = tk.Frame(scrollable_frame, bg='#10790c')
        frame.pack(fill='x', pady=10, padx=30)

        tk.Label(frame, text=label, font=("Arial", 11, "bold"),
                 bg="#10790c", fg='#ff002b').pack(anchor='w')

        tk.Label(frame, text=hint, font=("Arial", 9),
                 bg='#10790c', fg='#ff002b').pack(anchor='w')

        if key == 'password':
            entry = tk.Entry(frame, font=("Arial", 11), show="●",
                             bg='#10790c', fg='white',
                             relief='flat', bd=0,
                             highlightthickness=1, highlightcolor='#ff002b',
                             highlightbackground='#ff002b', insertbackground='white')
        else:
            entry = tk.Entry(frame, font=("Arial", 11),
                             bg='#10790c', fg='white',
                             relief='flat', bd=0,
                             highlightthickness=1, highlightcolor='#ff002b',
                             highlightbackground='#ff002b', insertbackground='white')

        entry.pack(fill='x', pady=5, ipady=6)
        entries[key] = entry

    # Блок для выбора фото
    photo_frame = tk.Frame(scrollable_frame, bg='#10790c')
    photo_frame.pack(fill='x', pady=10, padx=30)

    tk.Label(photo_frame, text="🖼️ ФОТОГРАФИЯ:", font=("Arial", 11, "bold"),
             bg="#10790c", fg='#ff002b').pack(anchor='w')

    tk.Label(photo_frame, text="(необязательно, jpg/png)", font=("Arial", 9),
             bg='#10790c', fg='#ff002b').pack(anchor='w')

    def select_photo():
        filetypes = [("Image files", "*.jpg *.jpeg *.png *.gif")]
        filename = filedialog.askopenfilename(title="Выберите фото", filetypes=filetypes)
        if filename:
            photo_source_var.set(filename)

    btn_photo = tk.Button(photo_frame, text="Выбрать файл", font=("Arial", 10),
                          bg="#0c3279", fg="white",
                          command=select_photo)
    btn_photo.pack(pady=5, anchor='w')

    tk.Label(photo_frame, textvariable=photo_source_var, font=("Arial", 9),
             bg='#10790c', fg='white').pack(anchor='w', pady=2)

    canvas.pack(side="left", fill="both", expand=True, padx=20, pady=10)
    scrollbar.pack(side="right", fill="y")

    btn_frame = tk.Frame(reg_window, bg="#10790c")
    btn_frame.pack(pady=20)

    def register():
        data = {
            'username': entries['username'].get(),
            'password': entries['password'].get(),
            'name': entries['name'].get(),
            'birth_date': entries['birth_date'].get(),
            'city': entries['city'].get(),
            'phone': entries['phone'].get(),
            'email': entries['email'].get()
        }

        for key, value in data.items():
            if not value:
                messagebox.showerror("ОШИБКА!", f"ЗАПОЛНИТЕ ПОЛЕ '{fields[key][0]}'!")
                return

        # Передаём исходный путь к фото (может быть пустым)
        photo_src = photo_source_var.get() if photo_source_var.get() else ""

        success, message = auth_logic.register_user(
            username=data['username'],
            password=data['password'],
            name=data['name'],
            birth_date=data['birth_date'],
            city=data['city'],
            phone=data['phone'],
            email=data['email'],
            photo_source_path=photo_src
        )

        if success:
            messagebox.showinfo("Отлично!", f"{message}\n\nТЕПЕРЬ ВЫ ПАРТИЕЦ!")
            reg_window.destroy()
        else:
            messagebox.showerror("ОШИБКА!", message)

    tk.Button(btn_frame, text="🤝 ДОБАВИТЬСЯ В БАЗУ 🤝",
              font=("Arial", 12, "bold"),
              command=register,
              bg="#ff0000", fg='white',
              width=25, height=2, cursor='hand2',
              relief='flat', bd=0).pack(pady=5)

    tk.Button(btn_frame, text="❌ ПОКИНУТЬ ПАРТИЮ ❌",
              font=("Arial", 10),
              command=reg_window.destroy,
              bg="#10790c", fg="#ff0000",
              width=20, height=1, cursor='hand2',
              relief='flat', bd=0).pack(pady=5)

    reg_window.bind('<Return>', lambda event: register())
    entries['username'].focus()