# login_view.py - Tampilan halaman login dan registrasi

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, 
    QPushButton, QLabel, QFrame, QStackedWidget
)
from PyQt6.QtCore import Qt, pyqtSignal


class LoginView(QWidget):
    """View untuk login dan registrasi"""
    
    login_requested = pyqtSignal(str, str)
    register_requested = pyqtSignal(str, str, str)
    admin_login_requested = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        container = QFrame()
        container.setFixedSize(380, 350)
        container.setStyleSheet("""
            QFrame {
                background-color: #2d2d2d;
                border-radius: 12px;
            }
        """)
        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(30, 25, 30, 25)
        container_layout.setSpacing(8)
        
        title = QLabel("SmartRent Manager")
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: white;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        container_layout.addWidget(title)
        
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFixedHeight(1)
        line.setStyleSheet("background-color: #444;")
        container_layout.addWidget(line)
        
        container_layout.addSpacing(15)
        
        self.stack = QStackedWidget()
        
        # Halaman Login User
        login_page = QWidget()
        login_layout = QVBoxLayout(login_page)
        login_layout.setContentsMargins(0, 0, 0, 0)
        login_layout.setSpacing(12)
        
        login_subtitle = QLabel("Sign in to your account")
        login_subtitle.setStyleSheet("font-size: 13px; color: #888;")
        login_subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        login_layout.addWidget(login_subtitle)
        
        login_layout.addSpacing(8)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")
        self.username_input.setFixedHeight(40)
        self.username_input.setStyleSheet(self.get_input_style())
        login_layout.addWidget(self.username_input)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setFixedHeight(40)
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setStyleSheet(self.get_input_style())
        login_layout.addWidget(self.password_input)
        
        login_btn = QPushButton("LOGIN")
        login_btn.setFixedHeight(40)
        login_btn.setStyleSheet(self.get_primary_btn_style())
        login_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        login_btn.clicked.connect(self.on_login_clicked)
        login_layout.addWidget(login_btn)
        
        links_layout = QHBoxLayout()
        
        register_link = QPushButton("Daftar")
        register_link.setStyleSheet(self.get_link_style())
        register_link.setCursor(Qt.CursorShape.PointingHandCursor)
        register_link.clicked.connect(self.switch_to_register)
        links_layout.addWidget(register_link)
        
        links_layout.addStretch()
        
        admin_link = QPushButton("Akses Admin")
        admin_link.setStyleSheet(self.get_link_style())
        admin_link.setCursor(Qt.CursorShape.PointingHandCursor)
        admin_link.clicked.connect(lambda: self.stack.setCurrentIndex(2))
        links_layout.addWidget(admin_link)
        
        login_layout.addLayout(links_layout)
        self.stack.addWidget(login_page)
        
        # Halaman Register
        register_page = QWidget()
        register_layout = QVBoxLayout(register_page)
        register_layout.setContentsMargins(0, 0, 0, 0)
        register_layout.setSpacing(12)
        
        reg_subtitle = QLabel("Create new account")
        reg_subtitle.setStyleSheet("font-size: 13px; color: #888;")
        reg_subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        register_layout.addWidget(reg_subtitle)
        
        self.fullname_input = QLineEdit()
        self.fullname_input.setPlaceholderText("Nama Lengkap")
        self.fullname_input.setFixedHeight(36)
        self.fullname_input.setStyleSheet(self.get_input_style())
        register_layout.addWidget(self.fullname_input)
        
        self.reg_username = QLineEdit()
        self.reg_username.setPlaceholderText("Username")
        self.reg_username.setFixedHeight(36)
        self.reg_username.setStyleSheet(self.get_input_style())
        register_layout.addWidget(self.reg_username)
        
        self.reg_password = QLineEdit()
        self.reg_password.setPlaceholderText("Password")
        self.reg_password.setFixedHeight(36)
        self.reg_password.setEchoMode(QLineEdit.EchoMode.Password)
        self.reg_password.setStyleSheet(self.get_input_style())
        register_layout.addWidget(self.reg_password)
        
        register_btn = QPushButton("DAFTAR")
        register_btn.setFixedHeight(40)
        register_btn.setStyleSheet(self.get_primary_btn_style())
        register_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        register_btn.clicked.connect(self.on_register_clicked)
        register_layout.addWidget(register_btn)
        
        back_link = QPushButton("← Kembali")
        back_link.setStyleSheet(self.get_link_style())
        back_link.setCursor(Qt.CursorShape.PointingHandCursor)
        back_link.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        register_layout.addWidget(back_link)
        
        self.stack.addWidget(register_page)
        
        # Halaman Login Admin
        admin_page = QWidget()
        admin_layout = QVBoxLayout(admin_page)
        admin_layout.setContentsMargins(0, 0, 0, 0)
        admin_layout.setSpacing(12)
        
        admin_subtitle = QLabel("Admin Access")
        admin_subtitle.setStyleSheet("font-size: 13px; color: #888;")
        admin_subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        admin_layout.addWidget(admin_subtitle)
        
        admin_layout.addSpacing(8)
        
        self.admin_pin = QLineEdit()
        self.admin_pin.setPlaceholderText("PIN Admin")
        self.admin_pin.setFixedHeight(40)
        self.admin_pin.setEchoMode(QLineEdit.EchoMode.Password)
        self.admin_pin.setStyleSheet(self.get_input_style())
        admin_layout.addWidget(self.admin_pin)
        
        admin_btn = QPushButton("LOGIN")
        admin_btn.setFixedHeight(40)
        admin_btn.setStyleSheet(self.get_primary_btn_style())
        admin_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        admin_btn.clicked.connect(self.on_admin_login_clicked)
        admin_layout.addWidget(admin_btn)
        
        admin_layout.addStretch()
        
        back_admin = QPushButton("← Kembali")
        back_admin.setStyleSheet(self.get_link_style())
        back_admin.setCursor(Qt.CursorShape.PointingHandCursor)
        back_admin.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        admin_layout.addWidget(back_admin)
        
        self.stack.addWidget(admin_page)
        
        container_layout.addWidget(self.stack)
        layout.addWidget(container)
    
    def get_input_style(self):
        return """
            QLineEdit {
                padding: 10px;
                border: none;
                border-radius: 6px;
                background-color: #3d3d3d;
                color: white;
                font-size: 13px;
            }
            QLineEdit:focus { background-color: #4d4d4d; }
        """
    
    def get_primary_btn_style(self):
        return """
            QPushButton {
                background-color: #9d4edd;
                color: white;
                border: none;
                border-radius: 6px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #7b2cbf; }
        """
    
    def get_link_style(self):
        return """
            QPushButton {
                background: transparent;
                color: #9d4edd;
                border: none;
                font-size: 12px;
                text-decoration: underline;
            }
            QPushButton:hover { color: #c77dff; }
        """

    def switch_to_register(self):
        self.stack.setCurrentIndex(1)

    def on_login_clicked(self):
        self.login_requested.emit(self.username_input.text(), self.password_input.text())

    def on_register_clicked(self):
        self.register_requested.emit(
            self.fullname_input.text(),
            self.reg_username.text(),
            self.reg_password.text()
        )

    def on_admin_login_clicked(self):
        self.admin_login_requested.emit(self.admin_pin.text())

    def show_error(self, message):
        from PyQt6.QtWidgets import QMessageBox
        QMessageBox.warning(self, "Error", message)

    def clear_inputs(self):
        self.username_input.clear()
        self.password_input.clear()
        self.fullname_input.clear()
        self.reg_username.clear()
        self.reg_password.clear()
        self.admin_pin.clear()
