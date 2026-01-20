# admin_dashboard_view.py - Tampilan dashboard admin

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, 
    QStackedWidget, QFrame, QGridLayout
)
from PyQt6.QtCore import Qt, pyqtSignal


class AdminDashboardView(QWidget):
    """Container dashboard admin"""
    
    menu_changed = pyqtSignal(str)
    logout_requested = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.nav_buttons = {}
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        self.content_stack = QStackedWidget()
        layout.addWidget(self.content_stack)

    def on_menu_click(self, key):
        self.menu_changed.emit(key)

    def add_page(self, widget):
        self.content_stack.addWidget(widget)

    def set_page(self, index):
        self.content_stack.setCurrentIndex(index)


class DashboardHomePage(QWidget):
    """Halaman home dengan card menu"""
    
    card_clicked = pyqtSignal(str)
    logout_requested = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(30)
        
        title_container = QWidget()
        title_layout = QVBoxLayout(title_container)
        title_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        main_title = QLabel("SmartRent Manager")
        main_title.setStyleSheet("font-size: 32px; font-weight: bold; color: #9d4edd;")
        main_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        subtitle = QLabel("Sistem Manajemen Kontrakan")
        subtitle.setStyleSheet("font-size: 18px; color: #9E9E9E;")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        title_layout.addWidget(main_title)
        title_layout.addWidget(subtitle)
        layout.addWidget(title_container)
        
        layout.addStretch()
        
        cards_container = QWidget()
        cards_layout = QHBoxLayout(cards_container)
        cards_layout.setSpacing(40)
        cards_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        card1 = self.create_card("🏠", "Kelola Unit", "units")
        card2 = self.create_card("👥", "Penyewa", "tenants")
        card3 = self.create_card("💰", "Pembayaran", "payments")
        card4 = self.create_card("📋", "Laporan", "reports")
        
        cards_layout.addWidget(card1)
        cards_layout.addWidget(card2)
        cards_layout.addWidget(card3)
        cards_layout.addWidget(card4)
        
        layout.addWidget(cards_container)
        layout.addStretch()
        
        logout_container = QWidget()
        logout_layout = QHBoxLayout(logout_container)
        logout_layout.setContentsMargins(0, 20, 0, 0)
        
        logout_btn = QPushButton("Kembali ke Login")
        logout_btn.setFixedWidth(200)
        logout_btn.setFixedHeight(45)
        logout_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        logout_btn.setStyleSheet("""
            QPushButton {
                background-color: #3c096c;
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #5a189a; }
        """)
        logout_btn.clicked.connect(self.logout_requested.emit)
        
        logout_layout.addWidget(logout_btn)
        logout_layout.addStretch()
        layout.addWidget(logout_container)
    
    def create_card(self, icon, title, key):
        card = QFrame()
        card.setFixedSize(180, 160)
        card.setCursor(Qt.CursorShape.PointingHandCursor)
        card.setStyleSheet("""
            QFrame {
                background-color: #5a189a;
                border-radius: 16px;
                border: 2px solid #7b2cbf;
            }
            QFrame:hover {
                background-color: #7b2cbf;
                border: 2px solid #9d4edd;
            }
        """)
        
        card_layout = QVBoxLayout(card)
        card_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.setSpacing(15)
        
        icon_label = QLabel(icon)
        icon_label.setStyleSheet("font-size: 48px; background: transparent;")
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        title_label = QLabel(title)
        title_label.setStyleSheet("font-size: 16px; font-weight: bold; color: white; background: transparent;")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        card_layout.addWidget(icon_label)
        card_layout.addWidget(title_label)
        
        card.mousePressEvent = lambda e, k=key: self.card_clicked.emit(k)
        
        return card
