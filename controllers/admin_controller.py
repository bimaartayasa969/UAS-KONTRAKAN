# admin_controller.py - Controller untuk dashboard admin

from PyQt6.QtWidgets import QTableWidgetItem, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from views.dialogs import UnitDialog, TenantDialog
import pandas as pd


class AdminController:
    """Controller manajemen admin"""
    
    def __init__(self, model, view, main_app):
        self.model = model
        self.view = view
        self.main_app = main_app
        
        self.view.menu_changed.connect(self.handle_menu_change)
        
        self.main_app.unit_page.add_btn.clicked.connect(self.add_unit)
        self.main_app.unit_page.edit_btn.clicked.connect(self.edit_unit)
        self.main_app.unit_page.delete_btn.clicked.connect(self.delete_unit)
        self.main_app.unit_page.refresh_btn.clicked.connect(self.load_units)
        
        self.main_app.tenant_page.refresh_btn.clicked.connect(self.load_tenants)
        self.main_app.tenant_page.edit_btn.clicked.connect(self.edit_tenant)
        self.main_app.tenant_page.delete_btn.clicked.connect(self.delete_tenant)
        
        self.main_app.payment_page.refresh_btn.clicked.connect(self.load_payments)
        self.main_app.payment_page.confirm_btn.clicked.connect(self.update_payment_status)
        self.main_app.payment_page.remind_btn.clicked.connect(self.send_reminder)
        
        self.main_app.report_page.refresh_btn.clicked.connect(self.load_reports)
        self.main_app.report_page.process_btn.clicked.connect(lambda: self.update_report_status('Diproses'))
        self.main_app.report_page.finish_btn.clicked.connect(lambda: self.update_report_status('Selesai'))
        
        self.view.set_page(1)

    def handle_menu_change(self, key):
        page_map = {'units': 0, 'tenants': 2, 'payments': 3, 'reports': 4}
        if key in page_map:
            self.view.set_page(page_map[key])
            if key == 'units': self.load_units()
            elif key == 'tenants': self.load_tenants()
            elif key == 'payments': self.load_payments()
            elif key == 'reports': self.load_reports()

    def load_units(self):
        units = self.model.fetch_all("SELECT id_rumah, blok_nomor, harga_sewa, status FROM rumah")
        table = self.main_app.unit_page.table
        table.setRowCount(0)
        
        for row_idx, row_data in enumerate(units):
            table.insertRow(row_idx)
            table.setItem(row_idx, 0, QTableWidgetItem(row_data[1]))
            table.setItem(row_idx, 1, QTableWidgetItem(f"Rp {row_data[2]:,}"))
            
            status_item = QTableWidgetItem(row_data[3])
            if row_data[3] == 'Tersedia':
                status_item.setForeground(Qt.GlobalColor.green)
            elif row_data[3] == 'Terisi':
                status_item.setForeground(Qt.GlobalColor.yellow)
            else:
                status_item.setForeground(Qt.GlobalColor.red)
            table.setItem(row_idx, 2, status_item)

    def add_unit(self):
        dialog = UnitDialog(self.main_app.unit_page)
        if dialog.exec():
            data = dialog.get_data()
            self.model.execute_query("INSERT INTO rumah (blok_nomor, harga_sewa, status) VALUES (?, ?, ?)",
                                     (data['blok'], data['harga'], data['status']))
            self.load_units()

    def edit_unit(self):
        table = self.main_app.unit_page.table
        row = table.currentRow()
        if row < 0:
            QMessageBox.warning(self.main_app.unit_page, "Peringatan", "Pilih unit yang akan diedit!")
            return
            
        units = self.model.fetch_all("SELECT id_rumah, blok_nomor, harga_sewa, status FROM rumah")
        unit = units[row]
        
        dialog = UnitDialog(self.main_app.unit_page, {'blok': unit[1], 'harga': unit[2], 'status': unit[3]})
        if dialog.exec():
            data = dialog.get_data()
            self.model.execute_query("UPDATE rumah SET blok_nomor = ?, harga_sewa = ?, status = ? WHERE id_rumah = ?",
                                     (data['blok'], data['harga'], data['status'], unit[0]))
            self.load_units()

    def delete_unit(self):
        table = self.main_app.unit_page.table
        row = table.currentRow()
        if row < 0:
            return
        
        units = self.model.fetch_all("SELECT id_rumah FROM rumah")
        res = QMessageBox.question(self.main_app.unit_page, "Konfirmasi", "Hapus unit ini?")
        if res == QMessageBox.StandardButton.Yes:
            self.model.execute_query("DELETE FROM rumah WHERE id_rumah = ?", (units[row][0],))
            self.load_units()

    def load_tenants(self):
        query = "SELECT p.id, p.nama, r.blok_nomor, p.harga FROM penyewa p JOIN rumah r ON p.id_rumah = r.id_rumah"
        tenants = self.model.fetch_all(query)
        table = self.main_app.tenant_page.table
        table.setRowCount(0)
        
        for row_idx, row_data in enumerate(tenants):
            table.insertRow(row_idx)
            table.setItem(row_idx, 0, QTableWidgetItem(row_data[1]))
            table.setItem(row_idx, 1, QTableWidgetItem(row_data[2]))
            table.setItem(row_idx, 2, QTableWidgetItem(f"Rp {row_data[3]:,}"))

    def edit_tenant(self):
        table = self.main_app.tenant_page.table
        row = table.currentRow()
        if row < 0:
            QMessageBox.warning(self.main_app.tenant_page, "Peringatan", "Pilih penyewa yang akan diedit!")
            return
            
        query = "SELECT p.id, p.nama, p.alamat, p.harga FROM penyewa p"
        tenants = self.model.fetch_all(query)
        tenant = tenants[row]
        
        dialog = TenantDialog(self.main_app.tenant_page, {'nama': tenant[1], 'alamat': tenant[2] or '', 'harga': tenant[3]})
        if dialog.exec():
            data = dialog.get_data()
            self.model.execute_query("UPDATE penyewa SET nama = ?, alamat = ?, harga = ? WHERE id = ?",
                                     (data['nama'], data['alamat'], data['harga'], tenant[0]))
            self.load_tenants()

    def delete_tenant(self):
        table = self.main_app.tenant_page.table
        row = table.currentRow()
        if row < 0:
            return
        
        tenants = self.model.fetch_all("SELECT id, id_rumah FROM penyewa")
        res = QMessageBox.question(self.main_app.tenant_page, "Konfirmasi", "Hapus penyewa ini?")
        if res == QMessageBox.StandardButton.Yes:
            self.model.execute_query("UPDATE rumah SET status = 'Tersedia' WHERE id_rumah = ?", (tenants[row][1],))
            self.model.execute_query("DELETE FROM penyewa WHERE id = ?", (tenants[row][0],))
            self.load_tenants()

    def load_payments(self):
        query = """
            SELECT b.id, p.nama, r.blok_nomor, b.total, b.status
            FROM pembayaran b
            JOIN penyewa p ON b.id_penyewa = p.id
            JOIN rumah r ON p.id_rumah = r.id_rumah
        """
        payments = self.model.fetch_all(query)
        table = self.main_app.payment_page.table
        table.setRowCount(0)
        
        for row_idx, row_data in enumerate(payments):
            table.insertRow(row_idx)
            table.setItem(row_idx, 0, QTableWidgetItem(row_data[1]))
            table.setItem(row_idx, 1, QTableWidgetItem(row_data[2]))
            table.setItem(row_idx, 2, QTableWidgetItem(f"Rp {row_data[3]:,}"))
            
            status_item = QTableWidgetItem(row_data[4])
            if row_data[4] == 'Lunas':
                status_item.setForeground(Qt.GlobalColor.green)
            elif row_data[4] == 'Setengah':
                status_item.setForeground(Qt.GlobalColor.yellow)
            else:
                status_item.setForeground(Qt.GlobalColor.red)
            table.setItem(row_idx, 3, status_item)

    def update_payment_status(self):
        table = self.main_app.payment_page.table
        row = table.currentRow()
        if row < 0:
            return
        
        payments = self.model.fetch_all("SELECT id FROM pembayaran")
        self.model.execute_query("UPDATE pembayaran SET status = 'Lunas' WHERE id = ?", (payments[row][0],))
        self.load_payments()

    def send_reminder(self):
        """Kirim peringatan pembayaran ke penyewa yang dipilih"""
        table = self.main_app.payment_page.table
        row = table.currentRow()
        if row < 0:
            QMessageBox.warning(self.main_app.payment_page, "Peringatan", "Pilih penyewa yang akan diberi pengingat!")
            return
        
        # Ambil data penyewa yang dipilih
        query = """
            SELECT b.id, p.id, p.nama, r.blok_nomor, b.total, b.status
            FROM pembayaran b
            JOIN penyewa p ON b.id_penyewa = p.id
            JOIN rumah r ON p.id_rumah = r.id_rumah
        """
        payments = self.model.fetch_all(query)
        payment = payments[row]
        
        id_penyewa = payment[1]
        nama = payment[2]
        blok = payment[3]
        total = payment[4]
        status = payment[5]
        
        # Konfirmasi pengiriman pengingat
        res = QMessageBox.question(
            self.main_app.payment_page, 
            "Konfirmasi Pengingat",
            f"Kirim pengingat pembayaran kepada:\n\n"
            f"Nama: {nama}\n"
            f"Unit: {blok}\n"
            f"Tagihan: Rp {total:,}\n"
            f"Status: {status}\n\n"
            f"Lanjutkan?"
        )
        
        if res == QMessageBox.StandardButton.Yes:
            # Simpan notifikasi ke database
            import datetime
            tanggal = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
            pesan = f"Pengingat Pembayaran: Tagihan Rp {total:,} untuk unit {blok} dengan status '{status}'. Segera lakukan pembayaran."
            
            self.model.execute_query(
                "INSERT INTO notifikasi (id_penyewa, pesan, tipe, tanggal) VALUES (?, ?, ?, ?)",
                (id_penyewa, pesan, "Pengingat Pembayaran", tanggal)
            )
            
            QMessageBox.information(
                self.main_app.payment_page, 
                "Sukses", 
                f"Pengingat pembayaran telah dikirim kepada {nama}."
            )

    def load_reports(self):
        query = """
            SELECT l.id, p.nama, r.blok_nomor, l.deskripsi, l.status
            FROM laporan l
            JOIN penyewa p ON l.id_penyewa = p.id
            JOIN rumah r ON p.id_rumah = r.id_rumah
            ORDER BY l.id DESC
        """
        reports = self.model.fetch_all(query)
        table = self.main_app.report_page.table
        table.setRowCount(0)
        
        for row_idx, row_data in enumerate(reports):
            table.insertRow(row_idx)
            table.setItem(row_idx, 0, QTableWidgetItem(str(row_data[0])))
            table.setItem(row_idx, 1, QTableWidgetItem(row_data[1]))
            table.setItem(row_idx, 2, QTableWidgetItem(row_data[2]))
            table.setItem(row_idx, 3, QTableWidgetItem(row_data[3]))
            
            status_item = QTableWidgetItem(row_data[4])
            if row_data[4] == 'Selesai':
                status_item.setForeground(Qt.GlobalColor.green)
            elif row_data[4] == 'Diproses':
                status_item.setForeground(Qt.GlobalColor.yellow)
            else:
                status_item.setForeground(Qt.GlobalColor.red)
            table.setItem(row_idx, 4, status_item)

    def update_report_status(self, new_status):
        table = self.main_app.report_page.table
        row = table.currentRow()
        if row < 0:
            return
        
        reports = self.model.fetch_all("SELECT id FROM laporan ORDER BY id DESC")
        self.model.execute_query("UPDATE laporan SET status = ? WHERE id = ?", (new_status, reports[row][0]))
        self.load_reports()
