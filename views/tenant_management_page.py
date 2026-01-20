# tenant_management_page.py - Halaman manajemen penyewa

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, 
    QHeaderView, QPushButton, QLabel, QFrame
)
from PyQt6.QtCore import Qt, pyqtSignal


class TenantManagementPage(QWidget):
    """Halaman kelola data penyewa"""
    
    back_requested = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        
        header_layout = QHBoxLayout()
        
        self.back_btn = QPushButton("← Kembali")
        self.back_btn.setFixedWidth(120)
        self.back_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.back_btn.setStyleSheet("""
            QPushButton { background-color: #3c096c; color: white; border: none; border-radius: 6px; padding: 8px; font-weight: bold; }
            QPushButton:hover { background-color: #5a189a; }
        """)
        self.back_btn.clicked.connect(self.back_requested.emit)
        header_layout.addWidget(self.back_btn)
        
        header_layout.addSpacing(20)
        
        title = QLabel("Data Penyewa Aktif")
        title.setObjectName("Title")
        header_layout.addWidget(title)
        header_layout.addStretch()
        
        layout.addLayout(header_layout)

        self.table_card = QFrame()
        self.table_card.setObjectName("Card")
        table_layout = QVBoxLayout(self.table_card)
        
        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Nama Penyewa", "Unit", "Harga Sewa"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        
        table_layout.addWidget(self.table)
        layout.addWidget(self.table_card)

        btn_layout = QHBoxLayout()
        
        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.setObjectName("Secondary")
        
        self.edit_btn = QPushButton("Edit Data")
        self.edit_btn.setObjectName("Secondary")
        
        self.delete_btn = QPushButton("Hapus")
        self.delete_btn.setObjectName("Secondary")
        self.delete_btn.setStyleSheet("color: #FF5252; border-color: #FF5252;")
        
        btn_layout.addWidget(self.refresh_btn)
        btn_layout.addWidget(self.edit_btn)
        btn_layout.addWidget(self.delete_btn)
        btn_layout.addStretch()
        
        layout.addLayout(btn_layout)
