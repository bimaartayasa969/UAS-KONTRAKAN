# login_controller.py - Controller untuk login dan registrasi

from PyQt6.QtWidgets import QMessageBox


class LoginController:
    """Controller autentikasi pengguna"""
    
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.view.login_requested.connect(self.handle_login)
        self.view.register_requested.connect(self.handle_register)
        self.view.admin_login_requested.connect(self.handle_admin_login)

    def handle_login(self, username, password):
        if not username or not password:
            self.view.show_error("Username dan Password harus diisi!")
            return

        query = "SELECT id, username, role, nama_lengkap FROM users WHERE username = ? AND password = ? AND role = 'user'"
        user = self.model.fetch_one(query, (username, password))

        if user:
            self.view.parent().parent().on_login_success(user)
        else:
            self.view.show_error("Username atau Password salah!")

    def handle_admin_login(self, pin):
        if not pin:
            self.view.show_error("PIN Admin harus diisi!")
            return

        query = "SELECT id, username, role, nama_lengkap FROM users WHERE role = 'admin' AND password = ?"
        user = self.model.fetch_one(query, (pin,))

        if user:
            self.view.parent().parent().on_login_success(user)
        else:
            self.view.show_error("PIN Admin salah!")

    def handle_register(self, fullname, username, password):
        if not fullname or not username or not password:
            self.view.show_error("Semua field harus diisi!")
            return

        existing = self.model.fetch_one("SELECT id FROM users WHERE username = ?", (username,))
        if existing:
            self.view.show_error("Username sudah terdaftar!")
            return

        try:
            query = "INSERT INTO users (username, password, role, nama_lengkap) VALUES (?, ?, ?, ?)"
            self.model.execute_query(query, (username, password, 'user', fullname))
            QMessageBox.information(self.view, "Sukses", "Pendaftaran berhasil! Silakan login.")
            self.view.stack.setCurrentIndex(0)
            self.view.clear_inputs()
        except Exception as e:
            self.view.show_error(f"Terjadi kesalahan: {str(e)}")
