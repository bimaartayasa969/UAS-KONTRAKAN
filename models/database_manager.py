# database_manager.py - Mengelola koneksi dan operasi database

import sqlite3
import os
import sys


class DatabaseManager:
    """Kelas untuk operasi database SQLite"""
    
    def __init__(self, db_name="kontrakan.db"):
        self.db_name = self.get_db_path(db_name)
        self.init_db()

    def get_db_path(self, db_name):
        """Mendapatkan path database yang dapat ditulis"""
        app_name = "SmartRentManager"
        
        if getattr(sys, 'frozen', False):
            # Jika dijalankan sebagai executable (PyInstaller)
            # Simpan di Local AppData pengguna
            base_dir = os.environ.get('LOCALAPPDATA', os.path.expanduser("~"))
            db_dir = os.path.join(base_dir, app_name)
        else:
            # Jika dijalankan sebagai script python biasa
            # Simpan di direktori proyek
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            db_dir = base_dir

        if not os.path.exists(db_dir):
            os.makedirs(db_dir)
            
        return os.path.join(db_dir, db_name)

    def get_connection(self):
        return sqlite3.connect(self.db_name)

    def init_db(self):
        conn = self.get_connection()
        cursor = conn.cursor()

        # Tabel users
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                role TEXT NOT NULL,
                nama_lengkap TEXT
            )
        """)

        cursor.execute("PRAGMA table_info(users)")
        columns = [col[1] for col in cursor.fetchall()]
        if 'nama_lengkap' not in columns:
            cursor.execute("ALTER TABLE users ADD COLUMN nama_lengkap TEXT")

        # Tabel rumah
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS rumah (
                id_rumah INTEGER PRIMARY KEY AUTOINCREMENT,
                blok_nomor TEXT NOT NULL,
                harga_sewa INTEGER NOT NULL,
                status TEXT DEFAULT 'Tersedia'
            )
        """)

        # Tabel penyewa
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS penyewa (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nama TEXT NOT NULL,
                alamat TEXT,
                harga INTEGER,
                id_user INTEGER,
                id_rumah INTEGER,
                FOREIGN KEY(id_user) REFERENCES users(id),
                FOREIGN KEY(id_rumah) REFERENCES rumah(id_rumah)
            )
        """)
        
        # Tabel pembayaran
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS pembayaran (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                id_penyewa INTEGER,
                bulan TEXT,
                total INTEGER,
                status TEXT DEFAULT 'Belum Lunas',
                FOREIGN KEY(id_penyewa) REFERENCES penyewa(id)
            )
        """)

        # Tabel laporan
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS laporan (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                id_penyewa INTEGER,
                deskripsi TEXT NOT NULL,
                status TEXT DEFAULT 'Pending',
                tanggal TEXT,
                FOREIGN KEY(id_penyewa) REFERENCES penyewa(id)
            )
        """)

        # Tabel notifikasi untuk peringatan pembayaran
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS notifikasi (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                id_penyewa INTEGER,
                pesan TEXT NOT NULL,
                tipe TEXT DEFAULT 'Pengingat',
                dibaca INTEGER DEFAULT 0,
                tanggal TEXT,
                FOREIGN KEY(id_penyewa) REFERENCES penyewa(id)
            )
        """)

        conn.commit()
        conn.close()
        self.seed_data()

    def seed_data(self):
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT id FROM users WHERE username = 'admin'")
        if not cursor.fetchone():
            cursor.execute("INSERT INTO users (username, password, role, nama_lengkap) VALUES (?, ?, ?, ?)",
                           ('admin', '123456', 'admin', 'Administrator'))

        cursor.execute("SELECT COUNT(*) FROM rumah")
        if cursor.fetchone()[0] < 5:
            for i in range(1, 6):
                blok = f"Blok A-{i:02d}"
                harga = 1000000 + (i * 100000)
                cursor.execute("INSERT OR IGNORE INTO rumah (blok_nomor, harga_sewa, status) VALUES (?, ?, ?)",
                               (blok, harga, 'Tersedia'))

        conn.commit()
        conn.close()

    def execute_query(self, query, params=()):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        conn.close()

    def fetch_all(self, query, params=()):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        res = cursor.fetchall()
        conn.close()
        return res

    def fetch_one(self, query, params=()):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        res = cursor.fetchone()
        conn.close()
        return res
