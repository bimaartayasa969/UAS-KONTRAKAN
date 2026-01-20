# user_dashboard_view.py - Tampilan dashboard user/penyewa

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QFrame, QPushButton, QTableWidget, QHeaderView, QTextEdit,
    QStackedWidget, QScrollArea
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QPixmap
import os
import sys

def get_resource_path(relative_path):
    """Mendapatkan path absolut ke resource, berfungsi untuk dev dan PyInstaller"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


class UserDashboardView(QWidget):
    """View dashboard penyewa"""
    
    unit_selected = pyqtSignal(int)
    payment_requested = pyqtSignal(str)
    
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        self.stack = QStackedWidget()
        
        self.selection_page = QWidget()
        self.setup_selection_view()
        self.stack.addWidget(self.selection_page)
        
        self.dashboard_page = QWidget()
        self.setup_dashboard_view()
        self.stack.addWidget(self.dashboard_page)
        
        main_layout.addWidget(self.stack)
        
        footer = QWidget()
        footer.setStyleSheet("background-color: #1a1a2e;")
        footer_layout = QHBoxLayout(footer)
        footer_layout.setContentsMargins(20, 10, 20, 10)
        
        self.welcome_label = QLabel("Selamat Datang")
        self.welcome_label.setStyleSheet("font-size: 14px; color: white;")
        footer_layout.addWidget(self.welcome_label)
        
        footer_layout.addStretch()
        
        self.logout_btn = QPushButton("Logout")
        self.logout_btn.setStyleSheet("""
            QPushButton { background-color: #5a189a; color: white; padding: 8px 20px; border-radius: 6px; }
            QPushButton:hover { background-color: #7b2cbf; }
        """)
        footer_layout.addWidget(self.logout_btn)
        
        main_layout.addWidget(footer)

    def setup_selection_view(self):
        layout = QVBoxLayout(self.selection_page)
        layout.setContentsMargins(40, 40, 40, 40)
        
        title = QLabel("Pilih Unit Kontrakan")
        title.setStyleSheet("font-size: 28px; font-weight: bold; color: #9d4edd;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")
        
        scroll_content = QWidget()
        self.cards_layout = QHBoxLayout(scroll_content)
        self.cards_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.cards_layout.setSpacing(30)
        
        scroll.setWidget(scroll_content)
        layout.addWidget(scroll)

    def create_unit_card(self, unit_id, blok, harga, status):
        card = QFrame()
        card.setFixedSize(280, 350)
        card.setStyleSheet("""
            QFrame {
                background-color: #16213e;
                border-radius: 16px;
                border: 2px solid #3c096c;
            }
        """)
        
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(15, 15, 15, 15)
        card_layout.setSpacing(10)
        
        img_label = QLabel()
        img_label.setFixedHeight(150)
        img_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        img_label.setStyleSheet("background-color: #1a1a2e; border-radius: 8px;")
        
        img_path = get_resource_path(os.path.join("assets", "house.png"))
        if os.path.exists(img_path):
            pixmap = QPixmap(img_path)
            img_label.setPixmap(pixmap.scaled(200, 130, Qt.AspectRatioMode.KeepAspectRatio))
        else:
            img_label.setText("🏠")
            img_label.setStyleSheet("font-size: 64px; background-color: #1a1a2e; border-radius: 8px;")
        
        card_layout.addWidget(img_label)
        
        blok_label = QLabel(blok)
        blok_label.setStyleSheet("font-size: 18px; font-weight: bold; color: white;")
        blok_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(blok_label)
        
        harga_label = QLabel(f"Rp {harga:,}/bulan")
        harga_label.setStyleSheet("font-size: 14px; color: #9d4edd;")
        harga_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(harga_label)
        
        status_label = QLabel(status)
        if status == 'Tersedia':
            status_label.setStyleSheet("color: #4CAF50; font-weight: bold;")
        else:
            status_label.setStyleSheet("color: #FF5252; font-weight: bold;")
        status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(status_label)
        
        card_layout.addStretch()
        
        if status == 'Tersedia':
            sewa_btn = QPushButton("Sewa Sekarang")
            sewa_btn.setCursor(Qt.CursorShape.PointingHandCursor)
            sewa_btn.setStyleSheet("""
                QPushButton { background-color: #7b2cbf; color: white; padding: 10px; border-radius: 8px; font-weight: bold; }
                QPushButton:hover { background-color: #9d4edd; }
            """)
            sewa_btn.clicked.connect(lambda checked, uid=unit_id: self.unit_selected.emit(uid))
            card_layout.addWidget(sewa_btn)
        else:
            disabled_btn = QPushButton("Tidak Tersedia")
            disabled_btn.setEnabled(False)
            disabled_btn.setStyleSheet("background-color: #444; color: #888; padding: 10px; border-radius: 8px;")
            card_layout.addWidget(disabled_btn)
        
        return card

    def setup_dashboard_view(self):
        main_layout = QVBoxLayout(self.dashboard_page)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Scroll area untuk menampung semua konten
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")
        
        scroll_content = QWidget()
        layout = QVBoxLayout(scroll_content)
        layout.setContentsMargins(40, 30, 40, 30)
        layout.setSpacing(15)
        
        header = QLabel("Dashboard Penyewa")
        header.setStyleSheet("font-size: 28px; font-weight: bold; color: #9d4edd;")
        layout.addWidget(header)
        
        info_row = QHBoxLayout()
        
        # === Card Unit ===
        unit_card = QFrame()
        unit_card.setMinimumHeight(100)
        unit_card.setStyleSheet("background-color: #16213e; border-radius: 12px;")
        unit_layout = QVBoxLayout(unit_card)
        unit_layout.setContentsMargins(20, 15, 20, 15)
        
        unit_title = QLabel("Unit Anda")
        unit_title.setStyleSheet("font-size: 14px; color: #888;")
        unit_layout.addWidget(unit_title)
        
        self.unit_num = QLabel("-")
        self.unit_num.setStyleSheet("font-size: 24px; font-weight: bold; color: white;")
        unit_layout.addWidget(self.unit_num)
        unit_layout.addStretch()
        
        info_row.addWidget(unit_card)
        
        # === Card Tagihan ===
        bill_card = QFrame()
        bill_card.setMinimumHeight(100)
        bill_card.setStyleSheet("background-color: #16213e; border-radius: 12px;")
        bill_layout = QVBoxLayout(bill_card)
        bill_layout.setContentsMargins(20, 15, 20, 15)
        
        bill_title = QLabel("Tagihan Bulan Ini")
        bill_title.setStyleSheet("font-size: 14px; color: #888;")
        bill_layout.addWidget(bill_title)
        
        self.bill_amount = QLabel("Rp 0")
        self.bill_amount.setStyleSheet("font-size: 24px; font-weight: bold; color: white;")
        bill_layout.addWidget(self.bill_amount)
        
        self.bill_status = QLabel("Status: -")
        self.bill_status.setStyleSheet("font-size: 12px; color: #888;")
        bill_layout.addWidget(self.bill_status)
        
        pay_row = QHBoxLayout()
        
        self.pay_dp_btn = QPushButton("Bayar DP 50%")
        self.pay_dp_btn.setStyleSheet("background-color: #5a189a; color: white; padding: 8px 16px; border-radius: 6px;")
        self.pay_dp_btn.clicked.connect(lambda: self.payment_requested.emit('dp'))
        pay_row.addWidget(self.pay_dp_btn)
        
        self.pay_full_btn = QPushButton("Bayar Lunas")
        self.pay_full_btn.setStyleSheet("background-color: #4CAF50; color: white; padding: 8px 16px; border-radius: 6px;")
        self.pay_full_btn.clicked.connect(lambda: self.payment_requested.emit('full'))
        pay_row.addWidget(self.pay_full_btn)
        
        bill_layout.addLayout(pay_row)
        info_row.addWidget(bill_card)
        
        layout.addLayout(info_row)
        
        # === Bagian Notifikasi ===
        notif_section = QLabel("📢 Notifikasi")
        notif_section.setStyleSheet("font-size: 16px; font-weight: bold; color: #FF9800;")
        layout.addWidget(notif_section)
        
        self.notif_table = QTableWidget()
        self.notif_table.setColumnCount(3)
        self.notif_table.setHorizontalHeaderLabels(["Tanggal", "Tipe", "Pesan"])
        self.notif_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.notif_table.setFixedHeight(100)
        self.notif_table.setStyleSheet("background-color: #16213e; color: white;")
        self.notif_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        layout.addWidget(self.notif_table)
        
        # === Bagian Laporan Kerusakan ===
        report_section = QLabel("🔧 Laporan Kerusakan")
        report_section.setStyleSheet("font-size: 16px; font-weight: bold; color: white;")
        layout.addWidget(report_section)
        
        report_card = QFrame()
        report_card.setStyleSheet("background-color: #16213e; border-radius: 12px; padding: 15px;")
        report_layout = QVBoxLayout(report_card)
        
        self.report_input = QTextEdit()
        self.report_input.setPlaceholderText("Tuliskan deskripsi kerusakan...")
        self.report_input.setFixedHeight(60)
        self.report_input.setStyleSheet("background-color: #1a1a2e; border: 1px solid #3c096c; border-radius: 8px; color: white; padding: 8px;")
        report_layout.addWidget(self.report_input)
        
        self.submit_report_btn = QPushButton("Kirim Laporan")
        self.submit_report_btn.setStyleSheet("background-color: #7b2cbf; color: white; padding: 10px; border-radius: 8px;")
        report_layout.addWidget(self.submit_report_btn)
        
        layout.addWidget(report_card)
        
        self.report_table = QTableWidget()
        self.report_table.setColumnCount(3)
        self.report_table.setHorizontalHeaderLabels(["Tanggal", "Deskripsi", "Status"])
        self.report_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.report_table.setFixedHeight(100)
        self.report_table.setStyleSheet("background-color: #16213e; color: white;")
        self.report_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        layout.addWidget(self.report_table)
        
        layout.addStretch()
        
        scroll.setWidget(scroll_content)
        main_layout.addWidget(scroll)

    def set_billing_info(self, month, amount, status):
        self.bill_amount.setText(f"Rp {amount:,}")
        self.bill_status.setText(f"Status: {status} ({month})")
        
        if status == 'Lunas':
            self.bill_status.setStyleSheet("color: #4CAF50;")
            self.pay_dp_btn.setEnabled(False)
            self.pay_full_btn.setEnabled(False)
        elif status == 'Setengah':
            self.bill_status.setStyleSheet("color: #FFC107;")
            self.pay_dp_btn.setEnabled(False)
        else:
            self.bill_status.setStyleSheet("color: #FF5252;")

    def show_selection(self):
        self.stack.setCurrentIndex(0)

    def show_dashboard(self):
        self.stack.setCurrentIndex(1)
