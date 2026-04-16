import tkinter as tk
from tkinter import messagebox
from auth_logic import AuthLogic
from registration_window import show_registration_window
from user_info_window import UserInfoWindow

class AuthApp:
    def __init__(self):
        self.auth_logic = AuthLogic()
        self.current_user = None

        self.root = tk.Tk()
        self.root.title("☭ Добро пожаловать в партию, Товарищ!!! ☭")
        self.root.geometry("900x850")
        self.root.configure(bg='#10790c')

        self._create_auth_window()

    def _create_auth_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        title_frame = tk.Frame(self.root, bg='#10790c')
        title_frame.pack(fill='x', pady=40)

        tk.Label(title_frame, text="☭ Кавказская Социал Демократическая Партия ☭",
                font=("Impact", 28, "bold"), bg="#10790c", fg="#ff0000").pack()

        tk.Label(title_frame, text="Предъявите данные, Товарищ!",
                font=("Arial", 12), bg="#10790c", fg="#ff0000").pack(pady=5)

        main_frame = tk.Frame(self.root, bg='#10790c', relief='groove', bd=3)
        main_frame.pack(pady=20, padx=40, fill='both', expand=True)

        tk.Label(main_frame, text="Ваш псевдоним:", font=("Arial", 12, "bold"),
                bg='#10790c', fg='#ff0000').pack(anchor='w', padx=30, pady=(20, 5))
        self.login_entry = tk.Entry(main_frame, font=("Arial", 12),
                                    bg='#10790c', fg='white',
                                    relief='flat', bd=0,
                                    highlightthickness=2, highlightcolor='#ff0000',
                                    highlightbackground='#ff0000', insertbackground='white')
        self.login_entry.pack(fill='x', pady=5, padx=30, ipady=8)

        tk.Label(main_frame, text="Ваш удостоверительный номер:", font=("Arial", 12, "bold"),
                bg='#10790c', fg='#ff0000').pack(anchor='w', padx=30, pady=(15, 5))
        self.password_entry = tk.Entry(main_frame, font=("Arial", 12), show="●",
                                        bg='#10790c', fg='white',
                                        relief='flat', bd=0,
                                        highlightthickness=2, highlightcolor='#ff0000',
                                        highlightbackground='#ff0000', insertbackground='white')
        self.password_entry.pack(fill='x', pady=5, padx=30, ipady=8)

        btn_frame = tk.Frame(main_frame, bg='#10790c')
        btn_frame.pack(pady=30)

        login_btn = tk.Button(btn_frame, text=" ЗАЙТИ В БАЗУ",
                             font=("Arial", 12, "bold"),
                             command=self._login,
                             bg='#ff0000', fg='white',
                             width=25, height=1, cursor='hand2',
                             relief='flat', bd=0)
        login_btn.pack(pady=5)

        reg_btn = tk.Button(btn_frame, text="Запись в Партию",
                           font=("Arial", 11),
                           command=self._open_registration_window,
                           bg="#0c3279", fg='#ff0000',
                           width=25, height=1, cursor='hand2',
                           relief='flat', bd=0)
        reg_btn.pack(pady=5)

        self.root.bind('<Return>', lambda event: self._login())
        self.login_entry.focus()

    def _open_registration_window(self):
        show_registration_window(self.root, self.auth_logic)

    def _login(self):
        username = self.login_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showerror("ОШИБКА!", "ПСЕВДОНИМ И УДОСТОВЕРИТЕЛЬНЫЙ НОМЕР ПРЕДЪЯВИТЕ!")
            return

        success, user, message = self.auth_logic.authenticate(username, password)

        if success:
            self.current_user = user
            self._open_user_info_window()
        else:
            messagebox.showerror("ВХОД ЗАПРЕЩЕН!", message)
            self.password_entry.delete(0, tk.END)

    def _open_user_info_window(self):
        def on_logout():
            self.root.deiconify()

        UserInfoWindow(
            parent=self.root,
            current_user=self.current_user,
            login_entry=self.login_entry,
            password_entry=self.password_entry,
            on_logout=on_logout
        )
        self.root.withdraw()

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = AuthApp()
    app.run()