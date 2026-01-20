# dialogs.py - Dialog form untuk tambah/edit data

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLineEdit, 
    QPushButton, QLabel, QComboBox, QFormLayout
)
from PyQt6.QtCore import Qt


class UnitDialog(QDialog):
    """Dialog tambah/edit unit"""
    
    def __init__(self, parent=None, data=None):
        super().__init__(parent)
        self.setWindowTitle("Tambah Unit" if not data else "Edit Unit")
        self.setFixedWidth(400)
        self.data = data
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.blok_input = QLineEdit()
        self.harga_input = QLineEdit()
        self.status_input = QComboBox()
        self.status_input.addItems(["Tersedia", "Terisi", "Perbaikan"])

        if self.data:
            self.blok_input.setText(self.data['blok'])
            self.harga_input.setText(str(self.data['harga']))
            self.status_input.setCurrentText(self.data['status'])

        form.addRow("Blok/Nomor:", self.blok_input)
        form.addRow("Harga Sewa:", self.harga_input)
        form.addRow("Status:", self.status_input)
        
        layout.addLayout(form)

        btn_layout = QHBoxLayout()
        
        self.save_btn = QPushButton("Simpan")
        self.save_btn.clicked.connect(self.accept)
        
        self.cancel_btn = QPushButton("Batal")
        self.cancel_btn.setObjectName("Secondary")
        self.cancel_btn.clicked.connect(self.reject)
        
        btn_layout.addWidget(self.cancel_btn)
        btn_layout.addWidget(self.save_btn)
        layout.addLayout(btn_layout)

    def get_data(self):
        return {
            "blok": self.blok_input.text(),
            "harga": self.harga_input.text(),
            "status": self.status_input.currentText()
        }


class TenantDialog(QDialog):
    """Dialog edit penyewa"""
    
    def __init__(self, parent=None, data=None):
        super().__init__(parent)
        self.setWindowTitle("Tambah Penyewa" if not data else "Edit Penyewa")
        self.setFixedWidth(400)
        self.data = data
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.nama_input = QLineEdit()
        self.alamat_input = QLineEdit()
        self.harga_input = QLineEdit()

        if self.data:
            self.nama_input.setText(self.data['nama'])
            self.alamat_input.setText(self.data['alamat'])
            self.harga_input.setText(str(self.data['harga']))

        form.addRow("Nama Lengkap:", self.nama_input)
        form.addRow("Alamat KTP:", self.alamat_input)
        form.addRow("Harga Disepakati:", self.harga_input)
        
        layout.addLayout(form)

        btn_layout = QHBoxLayout()
        
        self.save_btn = QPushButton("Simpan")
        self.save_btn.clicked.connect(self.accept)
        
        self.cancel_btn = QPushButton("Batal")
        self.cancel_btn.setObjectName("Secondary")
        self.cancel_btn.clicked.connect(self.reject)
        
        btn_layout.addWidget(self.cancel_btn)
        btn_layout.addWidget(self.save_btn)
        layout.addLayout(btn_layout)

    def get_data(self):
        return {
            "nama": self.nama_input.text(),
            "alamat": self.alamat_input.text(),
            "harga": self.harga_input.text()
        }
