# 🏠 Penyewaan Kontrakaan

Aplikasi manajemen penyewaan kontrakan berbasis **PyQt6** dengan arsitektur **MVC (Model-View-Controller)**. Sistem ini menyediakan fitur lengkap untuk pengelolaan unit kontrakan, penyewa, pembayaran, dan laporan kerusakan.

---

## 🌟 Fitur Utama

### 🔐 Sistem Login
- Autentikasi pengguna dengan role **Admin** dan **User (Penyewa)**
- Tampilan login modern dengan validasi input

### 🛡️ Dashboard Admin
- **Beranda**: Statistik jumlah unit, penyewa aktif, dan laporan pending
- **Kelola Unit**: CRUD data unit kontrakan (nama, alamat, harga, status)
- **Kelola Penyewa**: Manajemen data penyewa dan unit yang ditempati
- **Kelola Pembayaran**: Pencatatan dan monitoring pembayaran bulanan
- **Kelola Laporan**: Penanganan laporan kerusakan (Pending → In Progress → Resolved)
- **Export Data**: Cetak laporan ke format **Excel (.xlsx)** dan **PDF**

### 👤 Dashboard Penyewa
- **Pilih Unit**: Lihat daftar unit yang disewa dengan gambar
- **Detail Unit**: Informasi lengkap unit (alamat, harga, status)
- **Riwayat Pembayaran**: Histori pembayaran sewa
- **Notifikasi**: Pengingat jatuh tempo pembayaran
- **Lapor Kerusakan**: Kirim laporan maintenance dengan deskripsi
- **Status Laporan**: Pantau progress penanganan laporan

---

## 🎨 Teknologi

| Komponen | Teknologi |
|----------|-----------|
| Framework | PyQt6 |
| Database | SQLite |
| Arsitektur | MVC Pattern |
| Tema | Deep Space Blue |
| Export | Pandas, OpenPyXL, FPDF |

---

## 📂 Struktur Proyek

```
📦 UAS KONTRAKAN
 ┣ 📂 assets/
 ┃ ┣ 🖼️ LogoKontrakaan.png    # Logo aplikasi
 ┃ ┣ 🖼️ LogoKontrakaan.ico    # Icon untuk .exe
 ┃ ┗ 🎨 stylesheet.qss        # Styling aplikasi
 ┣ 📂 controllers/
 ┃ ┣ 📜 admin_controller.py   # Logika admin
 ┃ ┣ 📜 login_controller.py   # Logika login
 ┃ ┗ 📜 user_controller.py    # Logika penyewa
 ┣ 📂 models/
 ┃ ┗ 📜 database_manager.py   # Koneksi & query database
 ┣ 📂 views/
 ┃ ┣ 📜 login_view.py              # Halaman login
 ┃ ┣ 📜 admin_dashboard_view.py    # Dashboard admin
 ┃ ┣ 📜 user_dashboard_view.py     # Dashboard penyewa
 ┃ ┣ 📜 unit_management_page.py    # Halaman kelola unit
 ┃ ┣ 📜 tenant_management_page.py  # Halaman kelola penyewa
 ┃ ┣ 📜 payment_management_page.py # Halaman kelola pembayaran
 ┃ ┣ 📜 report_management_page.py  # Halaman kelola laporan
 ┃ ┗ 📜 dialogs.py                 # Dialog popup
 ┣ 📜 Main.py          # Entry point aplikasi
 ┣ 📜 Main.spec        # Konfigurasi PyInstaller
 ┗ 🗄️ kontrakan.db     # Database SQLite
```

---

## 🔑 Akun Demo

| Role | Username | Password |
|------|----------|----------|
| Admin | `admin` | `admin123` |
| Penyewa | `user1` - `user10` | `user1123` - `user10123` |

---

## 🚀 Cara Menjalankan

### Menjalankan dari Source
```bash
# Install dependencies
pip install PyQt6 pandas openpyxl fpdf pillow

# Jalankan aplikasi
python Main.py
```

### Build Executable (.exe)
```bash
pyinstaller Main.spec --clean
```
File .exe akan tersedia di folder `dist/Penyewaan Kontrakaan/`

---

## 📱 Alur Aplikasi

```
┌─────────────┐
│   LOGIN     │
└──────┬──────┘
       │
   ┌───┴───┐
   ▼       ▼
┌──────┐ ┌──────┐
│ADMIN │ │ USER │
└──┬───┘ └──┬───┘
   │        │
   ▼        ▼
┌──────────────────┐  ┌─────────────────┐
│ • Kelola Unit    │  │ • Pilih Unit    │
│ • Kelola Penyewa │  │ • Detail Unit   │
│ • Kelola Bayar   │  │ • Riwayat Bayar │
│ • Kelola Laporan │  │ • Lapor Rusak   │
│ • Export Data    │  │ • Status Lapor  │
└──────────────────┘  └─────────────────┘
```

---

*Developed with ❤️ using PyQt6*
