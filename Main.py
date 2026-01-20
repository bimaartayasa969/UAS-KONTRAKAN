# Main.py - Entry Point Aplikasi SmartRent Manager

import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QStackedWidget, QMessageBox, 
    QVBoxLayout, QLabel, QWidget
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon

from models.database_manager import DatabaseManager
from views.login_view import LoginView
from views.admin_dashboard_view import AdminDashboardView, DashboardHomePage
from views.user_dashboard_view import UserDashboardView
from views.unit_management_page import UnitManagementPage
from views.tenant_management_page import TenantManagementPage
from views.payment_management_page import PaymentManagementPage
from views.report_management_page import ReportManagementPage
from controllers.login_controller import LoginController
from controllers.admin_controller import AdminController
from controllers.user_controller import UserController


def get_resource_path(relative_path):
    """Mendapatkan path absolut ke resource, berfungsi untuk dev dan PyInstaller"""
    try:
        # PyInstaller membuat folder sementara dan menyimpan path di _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


class SmartRentApp(QMainWindow):
    """Kelas utama aplikasi"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Penyewaan Kontrakaan")
        
        # Set icon aplikasi
        icon_path = get_resource_path(os.path.join("assets", "LogoKontrakaan.png"))
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))
        
        self.resize(1200, 800)
        
        self.db = DatabaseManager()
        self.load_stylesheet()
        
        self.central_stack = QStackedWidget()
        self.setCentralWidget(self.central_stack)
        self.init_login()

    def load_stylesheet(self):
        qss_path = get_resource_path(os.path.join("assets", "stylesheet.qss"))
        if os.path.exists(qss_path):
            with open(qss_path, "r") as f:
                self.setStyleSheet(f.read())

    def init_login(self):
        self.login_view = LoginView()
        self.login_controller = LoginController(self.db, self.login_view)
        self.central_stack.addWidget(self.login_view)
        self.central_stack.setCurrentWidget(self.login_view)

    def on_login_success(self, user_data):
        user_id, username, role, full_name = user_data
        self.current_user = {"id": user_id, "username": username, "role": role, "name": full_name}
        
        if role == 'admin':
            self.show_admin_dashboard()
        else:
            self.show_user_dashboard()

    def show_admin_dashboard(self):
        self.admin_view = AdminDashboardView()
        self.admin_view.logout_requested.connect(self.logout)
        
        self.unit_page = UnitManagementPage()
        self.tenant_page = TenantManagementPage()
        self.payment_page = PaymentManagementPage()
        self.report_page = ReportManagementPage()
        
        self.unit_page.back_requested.connect(lambda: self.admin_view.set_page(1))
        self.tenant_page.back_requested.connect(lambda: self.admin_view.set_page(1))
        self.payment_page.back_requested.connect(lambda: self.admin_view.set_page(1))
        self.report_page.back_requested.connect(lambda: self.admin_view.set_page(1))
        
        self.dashboard_home = DashboardHomePage()
        self.dashboard_home.card_clicked.connect(self.admin_view.on_menu_click)
        self.dashboard_home.logout_requested.connect(self.logout)
        
        self.admin_view.add_page(self.unit_page)
        self.admin_view.add_page(self.dashboard_home)
        self.admin_view.add_page(self.tenant_page)
        self.admin_view.add_page(self.payment_page)
        self.admin_view.add_page(self.report_page)
        
        self.admin_controller = AdminController(self.db, self.admin_view, self)
        self.central_stack.addWidget(self.admin_view)
        self.central_stack.setCurrentWidget(self.admin_view)

    def show_user_dashboard(self):
        self.user_view = UserDashboardView()
        self.user_view.logout_btn.clicked.connect(self.logout)
        self.user_controller = UserController(self.db, self.user_view, self.current_user)
        self.central_stack.addWidget(self.user_view)
        self.central_stack.setCurrentWidget(self.user_view)

    def create_placeholder_page(self, text):
        page = QWidget()
        layout = QVBoxLayout(page)
        lbl = QLabel(text)
        lbl.setObjectName("Title")
        layout.addWidget(lbl, 0, Qt.AlignmentFlag.AlignCenter)
        return page

    def logout(self):
        self.central_stack.setCurrentWidget(self.login_view)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SmartRentApp()
    window.show()
    sys.exit(app.exec())