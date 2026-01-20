# user_controller.py - Controller untuk dashboard user/penyewa

from PyQt6.QtWidgets import QMessageBox, QTableWidgetItem
from PyQt6.QtCore import Qt
import datetime


class UserController:
    """Controller dashboard penyewa"""
    
    def __init__(self, model, view, user_data):
        self.model = model
        self.view = view
        self.user_data = user_data
        
        self.view.unit_selected.connect(self.handle_unit_selection)
        self.view.payment_requested.connect(self.handle_payment)
        self.view.submit_report_btn.clicked.connect(self.handle_report_submission)
        
        self.refresh_view()

    def refresh_view(self):
        self.view.welcome_label.setText(f"Selamat Datang, {self.user_data['name']}")
        
        query = "SELECT r.id_rumah, r.blok_nomor FROM rumah r JOIN penyewa p ON r.id_rumah = p.id_rumah WHERE p.id_user = ?"
        unit = self.model.fetch_one(query, (self.user_data['id'],))
        
        if unit:
            self.view.unit_num.setText(unit[1])
            self.view.show_dashboard()
            
            pay_query = """
                SELECT b.bulan, b.total, b.status 
                FROM pembayaran b
                JOIN penyewa p ON b.id_penyewa = p.id
                WHERE p.id_user = ?
                ORDER BY b.id DESC LIMIT 1
            """
            bill = self.model.fetch_one(pay_query, (self.user_data['id'],))
            if bill:
                self.view.set_billing_info(bill[0], bill[1], bill[2])
            
            self.load_reports()
            self.load_notifications()
        else:
            self.view.show_selection()
            self.load_available_units()

    def load_available_units(self):
        for i in reversed(range(self.view.cards_layout.count())): 
            self.view.cards_layout.itemAt(i).widget().setParent(None)

        units = self.model.fetch_all("SELECT id_rumah, blok_nomor, harga_sewa, status FROM rumah")
        for u in units:
            card = self.view.create_unit_card(u[0], u[1], u[2], u[3])
            self.view.cards_layout.addWidget(card)

    def handle_unit_selection(self, unit_id):
        status = self.model.fetch_one("SELECT status FROM rumah WHERE id_rumah = ?", (unit_id,))[0]
        if status == 'Terisi':
            QMessageBox.warning(self.view, "Gagal", "Maaf, kontrakan ini baru saja ditempati.")
            self.load_available_units()
            return

        self.model.execute_query("UPDATE rumah SET status = 'Terisi' WHERE id_rumah = ?", (unit_id,))
        
        query = "INSERT INTO penyewa (nama, id_user, id_rumah, harga) VALUES (?, ?, ?, (SELECT harga_sewa FROM rumah WHERE id_rumah = ?))"
        self.model.execute_query(query, (self.user_data['name'], self.user_data['id'], unit_id, unit_id))
        
        tenant_record = self.model.fetch_one("SELECT id, harga FROM penyewa WHERE id_user = ?", (self.user_data['id'],))
        
        if tenant_record:
            tenant_id = tenant_record[0]
            harga = tenant_record[1]
            current_month = datetime.datetime.now().strftime("%B %Y")
            
            query_pay = "INSERT INTO pembayaran (id_penyewa, bulan, total, status) VALUES (?, ?, ?, 'Belum Lunas')"
            self.model.execute_query(query_pay, (tenant_id, current_month, harga))

        QMessageBox.information(self.view, "Sukses", "Selamat! Kontrakan berhasil disewa.")
        self.refresh_view()

    def handle_payment(self, type):
        pay_query = "SELECT b.id, b.status FROM pembayaran b JOIN penyewa p ON b.id_penyewa = p.id WHERE p.id_user = ? ORDER BY b.id DESC LIMIT 1"
        bill = self.model.fetch_one(pay_query, (self.user_data['id'],))
        
        if not bill:
            return

        bill_id, current_status = bill
        new_status = 'Lunas' if type == 'full' else 'Setengah'
        
        msg = "Konfirmasi Pelunasan?" if type == 'full' else "Konfirmasi Pembayaran DP (50%)?"
        res = QMessageBox.question(self.view, "Konfirmasi Pembayaran", msg)
        
        if res == QMessageBox.StandardButton.Yes:
            self.model.execute_query("UPDATE pembayaran SET status = ? WHERE id = ?", (new_status, bill_id))
            QMessageBox.information(self.view, "Sukses", f"Pembayaran {new_status} berhasil!")
            self.refresh_view()

    def handle_report_submission(self):
        desc = self.view.report_input.toPlainText().strip()
        if not desc:
            QMessageBox.warning(self.view, "Peringatan", "Silakan tuliskan deskripsi kerusakan.")
            return

        tenant = self.model.fetch_one("SELECT id FROM penyewa WHERE id_user = ?", (self.user_data['id'],))
        if not tenant:
            return

        tenant_id = tenant[0]
        tanggal = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        
        query = "INSERT INTO laporan (id_penyewa, deskripsi, tanggal) VALUES (?, ?, ?)"
        self.model.execute_query(query, (tenant_id, desc, tanggal))
        
        QMessageBox.information(self.view, "Sukses", "Laporan Anda telah terkirim.")
        self.view.report_input.clear()
        self.load_reports()

    def load_reports(self):
        query = """
            SELECT tanggal, deskripsi, status 
            FROM laporan l
            JOIN penyewa p ON l.id_penyewa = p.id
            WHERE p.id_user = ?
            ORDER BY l.id DESC
        """
        reports = self.model.fetch_all(query, (self.user_data['id'],))
        table = self.view.report_table
        table.setRowCount(0)
        
        for row_idx, row_data in enumerate(reports):
            table.insertRow(row_idx)
            table.setItem(row_idx, 0, QTableWidgetItem(row_data[0]))
            table.setItem(row_idx, 1, QTableWidgetItem(row_data[1]))
            
            status_item = QTableWidgetItem(row_data[2])
            if row_data[2] == 'Selesai':
                status_item.setForeground(Qt.GlobalColor.green)
            elif row_data[2] == 'Diproses':
                status_item.setForeground(Qt.GlobalColor.yellow)
            else:
                status_item.setForeground(Qt.GlobalColor.red)
            
            table.setItem(row_idx, 2, status_item)

    def load_notifications(self):
        """Memuat notifikasi untuk penyewa dari database"""
        query = """
            SELECT n.tanggal, n.tipe, n.pesan
            FROM notifikasi n
            JOIN penyewa p ON n.id_penyewa = p.id
            WHERE p.id_user = ?
            ORDER BY n.id DESC
        """
        notifications = self.model.fetch_all(query, (self.user_data['id'],))
        table = self.view.notif_table
        table.setRowCount(0)
        
        for row_idx, row_data in enumerate(notifications):
            table.insertRow(row_idx)
            table.setItem(row_idx, 0, QTableWidgetItem(row_data[0] or ""))
            table.setItem(row_idx, 1, QTableWidgetItem(row_data[1] or ""))
            
            pesan_item = QTableWidgetItem(row_data[2] or "")
            pesan_item.setForeground(Qt.GlobalColor.yellow)
            table.setItem(row_idx, 2, pesan_item)
