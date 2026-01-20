# report_management_page.py - Halaman manajemen laporan kerusakan

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
    QLabel, QTableWidget, QHeaderView, QFrame
)
from PyQt6.QtCore import Qt, pyqtSignal


class ReportManagementPage(QWidget):
    """Halaman kelola laporan kerusakan"""
    
    back_requested = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        header = QWidget()
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(0, 0, 0, 0)
        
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
        
        title = QLabel("Laporan Kerusakan")
        title.setObjectName("Title")
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.setObjectName("Secondary")
        header_layout.addWidget(self.refresh_btn)
        
        layout.addWidget(header)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Penyewa", "Unit", "Deskripsi", "Status"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        layout.addWidget(self.table)

        btn_layout = QHBoxLayout()
        
        self.process_btn = QPushButton("Proses Perbaikan")
        self.process_btn.setObjectName("Primary")
        
        self.finish_btn = QPushButton("Tandai Selesai")
        self.finish_btn.setObjectName("Primary")
        
        btn_layout.addWidget(self.process_btn)
        btn_layout.addWidget(self.finish_btn)
        btn_layout.addStretch()
        
        layout.addLayout(btn_layout)
