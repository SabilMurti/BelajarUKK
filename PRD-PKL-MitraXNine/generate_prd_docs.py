#!/usr/bin/env python3
"""
Generator Dokumen Product Requirements Document (PRD) Projek PKL
Aplikasi: MitraXNine (mitrax9.com) - Business Center SMK Negeri 9 Semarang
Menghasilkan:
1. PRD_PROJEK_PKL_MITRAXNINE_SABIL.docx (Microsoft Word clean OOXML)
2. PRD_PROJEK_PKL_MITRAXNINE_SABIL.pdf  (Laporan PDF siap cetak via ReportLab)
"""
import io
import os
import shutil
import zipfile
from PIL import Image
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image as RLImage, Table, TableStyle,
    PageBreak, KeepTogether, Preformatted
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOK_DIR = os.path.join(BASE_DIR, "dokumen")
DIAG_DIR = os.path.join(DOK_DIR, "diagrams")
KUMPUL_DIR = os.path.join(BASE_DIR, "Yang Dikumpulin")
TEMPLATE_DOCX = "/root/projects/BelajarUKK/NineMart/Yang Dikumpulin/DOKUMENTASI_WEB_NINEMART_SABIL.docx"

os.makedirs(DOK_DIR, exist_ok=True)
os.makedirs(KUMPUL_DIR, exist_ok=True)

DOCX_OUT = os.path.join(DOK_DIR, "PRD_PROJEK_PKL_MITRAXNINE_SABIL.docx")
PDF_OUT = os.path.join(DOK_DIR, "PRD_PROJEK_PKL_MITRAXNINE_SABIL.pdf")

# ==============================================================================
# DATA KONTEN TERVERIFIKASI DARI KODE SUMBER MITRAXNINE
# ==============================================================================
META_INFO = [
    ("Judul Dokumen", "Product Requirements Document (PRD) Projek PKL"),
    ("Nama Aplikasi", "MitraXNine (https://mitrax9.com)"),
    ("Nama Siswa", "Rudie Sabilillah Azwan Murti (Sabil Murti)"),
    ("Rekan Tim PKL", "Zidan Fathul Hakim"),
    ("Kelas / Jurusan", "XII PPLG (Pengembangan Perangkat Lunak dan Gim)"),
    ("Sekolah / Mitra PKL", "Business Center (BC) SMK Negeri 9 Semarang"),
    ("Arsitektur & Stack", "Laravel 12 (PHP 8.2+, Sanctum, Reverb) + React 19 (Vite, Tailwind v4, Zustand) + SQLite WAL"),
]

KEUNGGULAN_ROWS = [
    (
        "Notifikasi Order Real-Time",
        "Hanya pesan teks manual tanpa bunyi/push otomatis.",
        "Umumnya butuh aplikasi native atau polling lambat.",
        "Laravel Reverb (WebSocket) + Echo + SSE Fallback + Web Push VAPID langsung ke browser admin & pelanggan."
    ),
    (
        "Alur Pembayaran Sekolah",
        "Hitung kembalian manual, rawan salah catat.",
        "Wajib gateway berbayar & tidak dukung tunai kelas.",
        "Multi-metode: Tunai (CASH + validasi cash_nominal & hitung change_amount), WhatsApp, dan QRIS COD."
    ),
    (
        "Model Bisnis Pre-Order & BC",
        "Rekap pre-order manual lewat chat grup.",
        "Mengunci stok fisik kaku sehingga produk PO ditolak.",
        "Tanpa penguncian stok fisik kaku; mendukung produk Utama, produk Mitra, Pre-Order, dan Flash Sale/Event."
    ),
    (
        "Keamanan & Kontrol Akses",
        "Tidak ada audit log atau verifikasi bot.",
        "Akses admin standar tanpa pembatasan perangkat.",
        "Cloudflare Turnstile, Sanctum Bearer Token, RoleMiddleware, Device Trust (revoke perangkat), & Activity Log."
    ),
    (
        "Efisiensi Infrastruktur",
        "Data tersebar di HP masing-masing admin.",
        "Butuh server RAM besar (MySQL + Node berat).",
        "SQLite WAL + mmap 256MB + busy_timeout 30s + Axios SWR Cache + kompresi WebP 1080px, stabil di VPS 1GB."
    ),
    (
        "Analitik & Laporan",
        "Rekap omzet harus dihitung manual di spreadsheet.",
        "Laporan terpotong biaya admin platform.",
        "ReportController: KPI growth %, tren harian/jam sibuk, loyalitas pelanggan (tier), ekspor XLSX & PDF."
    ),
]

TAHAPAN_ROWS = [
    ("Tahap 1", "Analisis Kebutuhan & Konsep Sistem", "Observasi alur pemesanan di BC SMKN 9 Semarang, identifikasi 4 aktor (Guest, Customer, Admin, Super Admin), dan penyusunan Mind Map XMind."),
    ("Tahap 2", "Perancangan Database & Kontrak API", "Merancang 17 tabel relasional via Laravel Migrations (users, partners, categories, products, orders, order_items, events, admin_devices, dll) serta routing REST API."),
    ("Tahap 3", "Pengembangan Backend (Laravel 12)", "Membangun file koneksi config/database.php (SQLite WAL), AppServiceProvider, Model Eloquent, Middleware keamanan, dan 15+ API Controller."),
    ("Tahap 4", "Pengembangan Frontend (React 19 + PWA)", "Membangun koneksi Axios (lib/api.js) + Echo (lib/echo.js), Zustand store, halaman Storefront pelanggan, dan Dashboard Admin."),
    ("Tahap 5", "Integrasi Keamanan & Real-Time", "Pemasangan Cloudflare Turnstile, hash integritas keranjang (cartIntegrity), Web Push VAPID, WebSocket Reverb, dan optimasi gambar WebP."),
    ("Tahap 6", "Pengujian & Deployment Produksi", "Verifikasi unit/fitur PHPUnit, build lokal frontend terkompresi (.br/.gz) via deploy.sh, dan rilis ke VPS Ubuntu (mitrax9.com)."),
]

DB_TABLES = [
    ("users", "id, name, email, phone, address, password, role, is_banned, ban_reason, last_active_at", "Menyimpan akun pelanggan, admin, dan super_admin beserta status ban & waktu aktif terakhir."),
    ("partners", "id, name, description, features (JSON), logo, is_active", "Master data mitra/unit usaha sekolah penyedia produk di Business Center."),
    ("categories", "id, name, slug, sort_order, is_active", "Kategori produk dengan urutan tampilan dan status aktif."),
    ("products", "id, partner_id (FK), category_id (FK), name, slug, sku, price, is_available, is_featured, is_preorder, is_flash_sale, variant_groups (JSON)", "Master katalog produk utama & mitra beserta atribut SEO, promo, dan grup varian."),
    ("product_variants", "id, product_id (FK), name, attributes (JSON), price_addition, is_available", "Kombinasi varian produk (ukuran/rasa) beserta tambahan harga."),
    ("product_images", "id, product_id (FK), url, is_primary, sort_order", "Galeri multi-foto produk berformat WebP teroptimasi."),
    ("coupons", "id, code, type (percentage/fixed), value, min_order, max_uses, used_count, expires_at", "Kode kupon diskon belanja dengan validasi kuota dan minimal transaksi."),
    ("events & event_product", "events: id, name, slug, mode, discount_type, discount_value, end_time | event_product: event_id, product_id", "Manajemen event promo/flash sale mode SELECTED_PRODUCTS atau STORE_WIDE."),
    ("orders", "id, user_id (FK), order_code, customer_name, customer_phone, customer_address, payment_method (WA/CASH), cash_nominal, change_amount, status, is_preorder, coupon_id (FK), subtotal, discount_amount, total_amount", "Header transaksi pesanan pelanggan lengkap dengan nominal tunai, kembalian, dan status."),
    ("order_items", "id, order_id (FK), product_id (FK), variant_id (FK), variant_name, quantity, price_at_purchase", "Detail item produk per pesanan untuk menjaga histori harga saat pembelian."),
    ("conversations & messages", "conversations: id, order_id (FK), is_closed | messages: conversation_id (FK), sender_type, body, is_read", "Sistem live chat terikat pada masing-masing pesanan."),
    ("settings", "id, key (UNIQUE), value (MEDIUMTEXT)", "Konfigurasi dinamis toko (nama, alamat, nomor WA, QRIS, banner, template pesan, mode maintenance)."),
    ("push_subscriptions", "id, user_id (FK), order_code, endpoint, public_key, auth_token", "Langganan Web Push Notification (VAPID) untuk admin dan guest tracking."),
    ("admin_devices & admin_activity_logs", "admin_devices: user_id, device_id, device_name, is_revoked | logs: action, entity_type, old_value, new_value, device_id", "Kontrol perangkat tepercaya (revoke) dan rekam jejak audit setiap aksi admin."),
]

SQL_DDL_SNIPPET = """-- 1. Tabel Master Pengguna & Kategori & Mitra
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    phone VARCHAR(20) NULL,
    address TEXT NULL,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(32) NOT NULL DEFAULT 'user', -- 'user' | 'admin' | 'super_admin'
    is_banned TINYINT(1) NOT NULL DEFAULT 0,
    last_active_at DATETIME NULL,
    created_at DATETIME, updated_at DATETIME
);

CREATE TABLE categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(255) NOT NULL UNIQUE,
    sort_order INTEGER NOT NULL DEFAULT 0,
    is_active TINYINT(1) NOT NULL DEFAULT 1
);

-- 2. Tabel Produk & Varian (dengan Indeks Performa)
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    partner_id INTEGER NULL REFERENCES partners(id) ON DELETE SET NULL,
    category_id INTEGER NOT NULL REFERENCES categories(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(255) NOT NULL UNIQUE,
    price DECIMAL(12,2) NOT NULL,
    is_available TINYINT(1) NOT NULL DEFAULT 1,
    is_featured TINYINT(1) NOT NULL DEFAULT 0,
    is_preorder TINYINT(1) NOT NULL DEFAULT 0,
    variant_groups TEXT NULL
);
CREATE INDEX idx_products_available_name ON products(is_available, name);

-- 3. Tabel Transaksi Orders & Order Items
CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NULL REFERENCES users(id) ON DELETE SET NULL,
    order_code VARCHAR(255) NOT NULL UNIQUE,
    customer_name VARCHAR(255) NOT NULL,
    customer_phone VARCHAR(255) NOT NULL,
    customer_address TEXT NULL,
    payment_method VARCHAR(16) NOT NULL, -- 'WA' | 'CASH'
    cash_nominal DECIMAL(12,2) NULL,
    change_amount DECIMAL(12,2) NULL,
    status VARCHAR(32) NOT NULL DEFAULT 'PENDING', -- PENDING|PAID|COMPLETED|CANCELLED
    is_preorder TINYINT(1) NOT NULL DEFAULT 0,
    coupon_id INTEGER NULL REFERENCES coupons(id) ON DELETE SET NULL,
    discount_amount DECIMAL(12,2) NOT NULL DEFAULT 0,
    subtotal DECIMAL(12,2) NOT NULL,
    total_amount DECIMAL(12,2) NOT NULL,
    created_at DATETIME, updated_at DATETIME
);

CREATE TABLE order_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
    product_id INTEGER NOT NULL REFERENCES products(id) ON DELETE CASCADE,
    variant_id INTEGER NULL REFERENCES product_variants(id) ON DELETE SET NULL,
    variant_name VARCHAR(255) NULL,
    quantity INTEGER NOT NULL,
    price_at_purchase DECIMAL(12,2) NOT NULL
);"""

BACKEND_CONN_SNIPPET = """// File: backend/config/database.php
'default' => env('DB_CONNECTION', 'sqlite'),
'connections' => [
    'sqlite' => [
        'driver' => 'sqlite',
        'database' => env('DB_DATABASE', database_path('database.sqlite')),
        'foreign_key_constraints' => env('DB_FOREIGN_KEYS', true),
        'busy_timeout' => env('DB_BUSY_TIMEOUT', 30000),
        'journal_mode' => env('DB_JOURNAL_MODE', 'WAL'),
        'synchronous' => env('DB_SYNCHRONOUS', 'NORMAL'),
        'transaction_mode' => 'IMMEDIATE',
    ],
    // Mendukung juga driver 'mysql' & 'mariadb' via .env
],

// File: backend/app/Providers/AppServiceProvider.php (Method boot)
if (config('database.default') === 'sqlite') {
    DB::statement('PRAGMA busy_timeout = 30000;');
    DB::statement('PRAGMA cache_size = -20000;');    // Cache RAM ~20MB
    DB::statement('PRAGMA mmap_size = 268435456;'); // 256MB Memory-Mapped I/O
    DB::statement('PRAGMA synchronous = NORMAL;');
}"""

FRONTEND_CONN_SNIPPET = """// File: frontend/src/lib/api.js
const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL ? `${import.meta.env.VITE_API_URL}/api` : '/api',
  headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
});

// Interceptor: otomatis sisipkan Token Sanctum & Header ID Perangkat
api.interceptors.request.use((config) => {
  const auth = localStorage.getItem('mitraxnine-auth');
  if (auth) {
    const { state } = JSON.parse(auth);
    if (state?.token) config.headers.Authorization = `Bearer ${state.token}`;
  }
  Object.assign(config.headers, getDeviceHeaders());
  return config;
});

// File: frontend/src/lib/echo.js (Koneksi Real-Time WebSocket Reverb)
export function getEcho(token) {
  return new Echo({
    broadcaster: 'reverb',
    key: import.meta.env.VITE_REVERB_APP_KEY,
    wsHost: window.location.hostname,
    authEndpoint: '/api/broadcasting/auth',
    auth: { headers: { Authorization: token ? `Bearer ${token}` : '' } },
  });
}"""

BACKEND_FUNCTIONS = [
    ("AuthController.php", "login(), register(), logout(), me(), myOrders(), purchaseStats(), updateProfile(), updatePassword()", "Autentikasi Sanctum + verifikasi Cloudflare Turnstile, cek status ban, riwayat order berbasis user_id, dan pembatasan ganti password admin hanya oleh super_admin."),
    ("Pub/CatalogController.php", "products(), featured(), flashSale(), product(), categories(), partners(), recommended(), clearCache()", "Menampilkan katalog dengan cache berversi, pencarian multi-token, kalkulasi harga event/flash sale otomatis, dan ranking rekomendasi produk."),
    ("Pub/CheckoutController.php", "store(), applyCoupon(), settings(), trackOrder(), cancelOrderByCustomer(), guestPushSubscribe()", "Memvalidasi Turnstile, memproses DB::transaction() atomik untuk order & item, hitung diskon kupon + nominal kembalian CASH, generate kode ORD-..., siarkan NewOrderCreated, serta pelacakan/pembatalan order."),
    ("Pub/ChatController.php & NotificationStreamController.php", "index(), store(), markAsRead(), stream()", "Menyediakan live chat pelanggan per order_code serta fallback Server-Sent Events (SSE) untuk notifikasi."),
    ("Admin/OrderController.php", "index(), show(), updateNotes(), bulkActions(), updateStatus(), dashboard(), export(), kitchenSummary()", "Kelola daftar pesanan + filter preorder/metode bayar, ubah status (PENDING/PAID/COMPLETED/CANCELLED), ringkasan dapur, statistik dashboard (omzet & growth), serta ekspor CSV/XLSX/PDF."),
    ("Admin/ProductController.php", "index(), store(), show(), update(), destroy(), bulkActions(), toggle(), storeOptimizedImage()", "CRUD produk & varian JSON kombinasi, konversi gambar otomatis ke WebP 1080px kualitas 82%, toggle ketersediaan, dan aksi massal."),
    ("Admin/CategoryController, CouponController, PartnerController, EventController", "index(), store(), show(), update(), destroy(), toggleStatus() (Event)", "CRUD master kategori, kupon diskon (% / nominal), mitra usaha sekolah, dan event promo (SELECTED_PRODUCTS / STORE_WIDE)."),
    ("Admin/ReportController.php", "analytics(), export(), parseDateRange(), calculateKpis(), buildSalesTrend(), buildCustomerLoyalty()", "Menyajikan analitik bisnis mendalam: pertumbuhan omzet, produk terlaris, distribusi metode bayar, jam/hari sibuk, loyalitas pelanggan, dan ekspor laporan."),
    ("Admin/DeviceController.php & ActivityLogController.php", "register(), rename(), revoke(), unrevoke(), index(), stats(), logFrontendEvent()", "Mendaftarkan perangkat admin (X-Device-Id), mencabut akses perangkat bermasalah secara instan, serta mencatat audit log perubahan data."),
    ("SuperAdmin/UserController.php & SettingController.php", "index(), store(), update(), destroy(), resetPassword(), toggleBan(), forceLogout(), uploadAsset()", "Manajemen pengguna lintas role, blokir akun, paksa logout semua token, ekspor CSV/PDF profil, serta pengaturan branding/QRIS/maintenance toko."),
]

FRONTEND_FUNCTIONS = [
    ("App.jsx & Stores (authStore.js, cartStore.js, settingsStore.js)", "CustomerMaintenanceGuard(), AdminGuard(), SuperAdminGuard(), CustomerGuard(), login(), register(), logout(), addItem(), toggleSelectItem(), selectedTotal()", "Mengatur lazy loading seluruh rute, proteksi halaman berdasarkan role & mode maintenance, persistensi sesi Sanctum di localStorage, dan manajemen keranjang belanja bersegel integritas."),
    ("HomePage.jsx & CatalogPage.jsx", "HomePage(), loadFlashSale(), CatalogPage(), updateParams(), handleSearchSubmit()", "Menampilkan beranda toko, hitung mundur event/flash sale, kategori, daftar mitra, pencarian kata kunci, dan filter tab Utama/Mitra."),
    ("ProductPage.jsx & CartPage.jsx", "ProductPage(), handleOptionSelect(), handleAddToCart(), CartPage(), handleToggleItem(), handleProceedCheckout()", "Pemilihan kombinasi varian produk dengan kalkulasi harga dinamis, galeri foto, pemilihan item keranjang, dan validasi menuju checkout."),
    ("CheckoutPage.jsx", "CheckoutPage(), handleApplyCoupon(), handleSubmitOrder()", "Formulir data pemesan, pemasangan kupon diskon, verifikasi captcha Cloudflare Turnstile, validasi cash_nominal >= total, verifikasi cartIntegrity hash, dan pengiriman pesanan."),
    ("OrderTrackingPage.jsx & CustomerChatPage.jsx & CustomerAccountPage.jsx", "fetchTrackOrder(), handleCancelOrder(), handleStatusUpdate(), handleDownloadReceipt(), handleSend(), handleExportPdf()", "Pelacakan status order real-time via Reverb & Web Push, cetak struk belanja PDF di klien, pembatalan mandiri jika PENDING, live chat dengan admin, dan profil tier pelanggan."),
    ("admin/DashboardPage.jsx & admin/OrdersPage.jsx", "fetchDashboardData(), fetchOrders(), handleNewOrder(), handleStatusUpdate(), buildWaMessage(), handleSaveNotes(), handleStartLiveChat()", "Ringkasan KPI real-time, penerimaan notifikasi order baru berdering otomatis, pemrosesan status pesanan, cetak invoice, kitchen summary, dan templat balasan WhatsApp."),
    ("admin/ProductFormPage.jsx & ProductsPage.jsx & Categories/Coupons/EventsPage", "handleImageChange(), addVariantAttribute(), generateSeo(), handleToggle(), requestBulkAction(), openCreateModal()", "Formulir produk multi-gambar terkompresi sisi klien (imageCompressor.js), generator matriks varian otomatis, dan pengelolaan promo event/kupon."),
    ("admin/ReportsPage.jsx & LogsPage.jsx & UsersPage.jsx & SettingsPage.jsx", "fetchAnalytics(), handleExportExcel(), handleRevokeDevice(), openBanModal(), handleResetPassword(), handleAssetUpload()", "Visualisasi grafik analitik penjualan & ekspor XLSX/PDF, audit aktivitas admin, pencabutan perangkat, manajemen ban/reset user, dan unggah aset QRIS/logo toko."),
]

SLIDE_PLAN_ROWS = [
    ("Slide 1", "01:00", "Judul & Cover Projek PKL", "Perkenalan diri, identitas kelas XII PPLG, konteks PKL BC SMKN 9 Semarang, dan ringkasan sistem MitraXNine."),
    ("Slide 2", "01:00", "Konsep Sistem (Mind Map / XMind)", "Masalah operasional manual BC dan konsep sistem terpadu dalam 4 cabang Mind Map."),
    ("Slide 3", "01:30", "Alur Flowchart Pelanggan & Admin", "Penjelasan alur belanja (Katalog -> Checkout -> Tracking) dan alur Admin (Login/Device -> Proses Order -> Laporan)."),
    ("Slide 4", "01:00", "Keunggulan Sistem", "Perbandingan MitraXNine vs cara manual/POS biasa (Reverb real-time, Cash nominal/QRIS, Pre-Order, Turnstile, SQLite WAL)."),
    ("Slide 5", "01:30", "Tahapan Pengerjaan & Sintak Database", "6 fase SDLC proyek serta struktur & sintak DDL 17 tabel relasional beserta indeks performa."),
    ("Slide 6", "01:30", "File Koneksi & Arsitektur Backend", "Penjelasan config/database.php (WAL), lib/api.js (Axios + Sanctum), echo.js (Reverb), dan fungsi Controller inti."),
    ("Slide 7", "01:30", "Halaman Frontend & Fungsi Script", "Pemetaan rute App.jsx, halaman Pelanggan & Admin, Zustand store, dan fungsi aksi pada masing-masing script."),
    ("Slide 8", "01:00", "Keamanan, Pengujian & Penutup", "Ringkasan pengamanan zero-trust, hasil deployment produksi mitrax9.com, kesimpulan, dan sesi tanya jawab."),
]


# ==============================================================================
# HELPER WORD (.DOCX)
# ==============================================================================
def set_cell_bg(cell, hex_color):
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)


def set_cell_margins(cell, top=80, bottom=80, left=110, right=110):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)


def add_styled_table(doc, headers, rows, col_widths):
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    for c_i, h_text in enumerate(headers):
        cell = tbl.rows[0].cells[c_i]
        cell.width = Inches(col_widths[c_i])
        p = cell.paragraphs[0]
        r = p.add_run(h_text)
        r.font.name = "Segoe UI"
        r.font.size = Pt(9)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)
        set_cell_bg(cell, "0F172A")
        set_cell_margins(cell, 70, 70, 90, 90)
    for r_i, row_vals in enumerate(rows, start=1):
        bg = "F8FAFC" if r_i % 2 == 1 else "FFFFFF"
        for c_i, val in enumerate(row_vals):
            cell = tbl.rows[r_i].cells[c_i]
            cell.width = Inches(col_widths[c_i])
            p = cell.paragraphs[0]
            r = p.add_run(str(val))
            r.font.name = "Segoe UI"
            r.font.size = Pt(8.5)
            if c_i == 0:
                r.font.bold = True
            r.font.color.rgb = RGBColor(30, 41, 59)
            set_cell_bg(cell, bg)
            set_cell_margins(cell, 65, 65, 90, 90)
    doc.add_paragraph()


def add_code_block_docx(doc, title_label, code_str):
    p_lbl = doc.add_paragraph()
    p_lbl.paragraph_format.space_before = Pt(4)
    p_lbl.paragraph_format.space_after = Pt(2)
    rl = p_lbl.add_run(title_label)
    rl.font.name = "Segoe UI"
    rl.font.size = Pt(9)
    rl.font.bold = True
    rl.font.color.rgb = RGBColor(2, 132, 199)

    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.rows[0].cells[0]
    cell.width = Inches(6.27)
    set_cell_bg(cell, "F1F5F9")
    set_cell_margins(cell, 100, 100, 140, 140)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(code_str)
    r.font.name = "Consolas"
    r.font.size = Pt(7.5)
    r.font.color.rgb = RGBColor(15, 23, 42)
    doc.add_paragraph()


def add_heading_1(doc, text):
    h = doc.add_heading(text, level=1)
    h.style.font.name = "Segoe UI"
    h.style.font.color.rgb = RGBColor(2, 132, 199)
    return h


def add_heading_2(doc, text):
    h = doc.add_heading(text, level=2)
    h.style.font.name = "Segoe UI"
    h.style.font.color.rgb = RGBColor(15, 23, 42)
    return h


def add_figure_docx(doc, img_path, caption):
    if not os.path.exists(img_path):
        return
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_img = p_img.add_run()
    run_img.add_picture(img_path, width=Inches(6.1))
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rc = p_cap.add_run(caption)
    rc.font.name = "Segoe UI"
    rc.font.size = Pt(8.5)
    rc.italic = True
    rc.font.color.rgb = RGBColor(100, 116, 139)


def build_docx():
    if os.path.exists(TEMPLATE_DOCX):
        with open(TEMPLATE_DOCX, "rb") as f:
            t_data = f.read()
        zin = zipfile.ZipFile(io.BytesIO(t_data))
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                raw = zin.read(item.filename)
                if item.filename == "word/styles.xml":
                    raw = raw.replace(b'w:val="Heading 1"', b'w:val="heading 1"')
                    raw = raw.replace(b'w:val="Heading 2"', b'w:val="heading 2"')
                    raw = raw.replace(b'w:val="Heading 3"', b'w:val="heading 3"')
                zout.writestr(item, raw)
        buf.seek(0)
        doc = Document(buf)
        body = doc._body._element
        for child in list(body):
            if not child.tag.endswith("sectPr"):
                body.remove(child)
    else:
        doc = Document()

    for section in doc.sections:
        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.85)
        section.left_margin = Inches(0.95)
        section.right_margin = Inches(0.95)
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)

    doc.core_properties.title = "Product Requirements Document (PRD) Projek PKL - MitraXNine"
    doc.core_properties.author = "Rudie Sabilillah Azwan Murti"
    doc.core_properties.last_modified_by = "Rudie Sabilillah Azwan Murti"
    doc.core_properties.comments = ""

    style_normal = doc.styles["Normal"]
    style_normal.font.name = "Segoe UI"
    style_normal.font.size = Pt(10)
    style_normal.font.color.rgb = RGBColor(30, 41, 59)

    # COVER / JUDUL PROJEK
    p_badge = doc.add_paragraph()
    p_badge.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rb = p_badge.add_run("DOKUMEN SPESIFIKASI PRODUK & ARSITEKTUR SISTEM (PRD)")
    rb.font.size = Pt(10)
    rb.font.bold = True
    rb.font.color.rgb = RGBColor(2, 132, 199)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rt = p_title.add_run("PRODUCT REQUIREMENTS DOCUMENT (PRD)\nPROJEK PRAKTIK KERJA LAPANGAN (PKL)")
    rt.font.size = Pt(20)
    rt.font.bold = True
    rt.font.color.rgb = RGBColor(15, 23, 42)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rs = p_sub.add_run(
        "MitraXNine (mitrax9.com) — Aplikasi Web E-Commerce & Manajemen Order\n"
        "Business Center (BC) SMK Negeri 9 Semarang\n"
        "Kelas XII Jurusan Pengembangan Perangkat Lunak dan Gim (PPLG)"
    )
    rs.font.size = Pt(11.5)
    rs.font.color.rgb = RGBColor(71, 85, 105)

    doc.add_paragraph()
    add_styled_table(doc, ["Atribut Projek", "Keterangan Resmi"], META_INFO, [2.1, 4.17])

    p_ringkas = doc.add_paragraph(
        "Ringkasan Eksekutif: MitraXNine adalah platform web e-commerce dan manajemen operasional order "
        "yang dirancang khusus untuk Business Center (BC) SMK Negeri 9 Semarang guna mendigitalkan proses "
        "pemesanan produk sekolah dan produk mitra secara real-time. Sistem ini memisahkan antarmuka Storefront "
        "berbasis React 19 + PWA dan REST API Laravel 12 yang diamankan dengan Sanctum, Cloudflare Turnstile, "
        "serta perangkat terpercaya (Device Trust)."
    )
    p_ringkas.paragraph_format.space_after = Pt(6)

    # BAB 1: KONSEP SISTEM & MIND MAP
    doc.add_page_break()
    add_heading_1(doc, "1. Konsep Sistem Projek (Mind Map / XMind)")
    doc.add_paragraph(
        "Sebelum implementasi kode, konsep sistem MitraXNine dipetakan menggunakan Mind Map (tersedia pula "
        "berkas sumber asli MindMap_Sistem_MitraXNine.xmind) yang membagi ekosistem menjadi 4 pilar utama: "
        "(1) Aktor & Hak Akses, (2) Modul Pelanggan/Storefront, (3) Modul Admin & Operasional, serta "
        "(4) Arsitektur Teknis & Keamanan Zero-Trust."
    )
    add_figure_docx(
        doc,
        os.path.join(DIAG_DIR, "01_mindmap_sistem_mitraxnine.png"),
        "Gambar 1.1: Mind Map Konsep Sistem Projek PKL MitraXNine (dieksport juga ke MindMap_Sistem_MitraXNine.xmind)"
    )

    # BAB 2: FLOWCHART
    doc.add_page_break()
    add_heading_1(doc, "2. Alur Flowchart Web & Aplikasi")
    add_heading_2(doc, "2.1 Flowchart Alur Pelanggan (Storefront)")
    doc.add_paragraph(
        "Pelanggan dapat menjelajah katalog tanpa login wajib (guest checkout) maupun menggunakan akun terdaftar. "
        "Sistem memeriksa mode maintenance terlebih dahulu, lalu memandu pelanggan memilih produk/varian, "
        "memasang kupon, memilih metode pembayaran (CASH dengan validasi nominal tunai atau WA/QRIS COD), "
        "memverifikasi Cloudflare Turnstile, hingga menerima kode pesanan ORD-YYYYMMDD-XXXX untuk pelacakan "
        "dan live chat secara real-time."
    )
    add_figure_docx(
        doc,
        os.path.join(DIAG_DIR, "02_flowchart_pelanggan_mitraxnine.png"),
        "Gambar 2.1: Flowchart Alur Pengguna (Pelanggan) MitraXNine"
    )

    doc.add_page_break()
    add_heading_2(doc, "2.2 Flowchart Alur Admin & Super Admin")
    doc.add_paragraph(
        "Akses panel admin dilindungi oleh 3 lapis middleware: auth:sanctum, RoleMiddleware, dan CheckDeviceStatus. "
        "Setelah autentikasi berhasil, admin menerima notifikasi pesanan baru secara instan melalui Laravel Reverb "
        "WebSocket dan Web Push VAPID, lalu mengelola status pesanan, katalog produk, promo event, laporan analitik, "
        "hingga audit log perangkat oleh Super Admin."
    )
    add_figure_docx(
        doc,
        os.path.join(DIAG_DIR, "03_flowchart_admin_mitraxnine.png"),
        "Gambar 2.2: Flowchart Alur Admin dan Super Admin MitraXNine"
    )

    # BAB 3: KEUNGGULAN SISTEM
    doc.add_page_break()
    add_heading_1(doc, "3. Keunggulan Sistem Dibanding Sistem Sejenisnya")
    doc.add_paragraph(
        "Tabel berikut membandingkan keunggulan kompetitif MitraXNine terhadap pencatatan order manual (WhatsApp/kertas) "
        "maupun aplikasi POS/marketplace umum:"
    )
    add_styled_table(
        doc,
        ["Aspek Sistem", "Order Manual (WA/Kertas)", "Marketplace / POS Umum", "Keunggulan MitraXNine"],
        KEUNGGULAN_ROWS,
        [1.3, 1.45, 1.5, 2.02],
    )

    # BAB 4 & 5: TAHAPAN PENGERJAAN, SINTAK DATABASE & FILE KONEKSI
    add_heading_1(doc, "4. Tahapan Pengerjaan Projek (SDLC)")
    add_styled_table(
        doc,
        ["Tahap", "Fase Pengerjaan", "Aktivitas & Keluaran Utama"],
        TAHAPAN_ROWS,
        [0.85, 1.9, 3.52],
    )

    doc.add_page_break()
    add_heading_1(doc, "5. Sintak Pembuatan Database & File Koneksi")
    add_heading_2(doc, "5.1 Struktur Tabel & Sintak Pembuatan Database")
    doc.add_paragraph(
        "Basis data MitraXNine dibangun menggunakan skema relasional 17 tabel utama melalui Laravel Migrations "
        "(mendukung SQLite WAL mode di produksi maupun MySQL/MariaDB). Seluruh relasi kunci asing (Foreign Key) "
        "dilengkapi aturan ON DELETE CASCADE / SET NULL serta indeks komposit untuk mencegah table scan."
    )
    add_styled_table(
        doc,
        ["Nama Tabel", "Kolom Kunci & Utama", "Fungsi dalam Sistem"],
        DB_TABLES,
        [1.35, 2.55, 2.37],
    )
    add_code_block_docx(doc, "Sintak DDL Pembuatan Tabel Inti (SQLite / SQL Relasional):", SQL_DDL_SNIPPET)

    add_heading_2(doc, "5.2 Pembuatan File Koneksi (Backend & Frontend)")
    doc.add_paragraph(
        "Koneksi basis data diatur secara terpusat di backend/config/database.php dan dioptimasi saat startup pada "
        "AppServiceProvider::boot() (WAL mode, busy_timeout 30 detik, cache_size 20MB, mmap_size 256MB). "
        "Pada sisi frontend, koneksi HTTP diatur di frontend/src/lib/api.js dan koneksi WebSocket di lib/echo.js."
    )
    add_code_block_docx(doc, "Kode Koneksi Backend (config/database.php & AppServiceProvider.php):", BACKEND_CONN_SNIPPET)
    add_code_block_docx(doc, "Kode Koneksi Frontend (src/lib/api.js & src/lib/echo.js):", FRONTEND_CONN_SNIPPET)

    # BAB 6: HALAMAN, AKSI & PENJELASAN FUNCTION SCRIPT
    doc.add_page_break()
    add_heading_1(doc, "6. File Halaman, Aksi & Penjelasan Function Script")
    add_heading_2(doc, "6.1 Script Controller Backend (backend/app/Http/Controllers/Api/)")
    doc.add_paragraph(
        "Seluruh endpoint API dikelompokkan dalam routes/api.php menjadi rute Publik (/catalog, /checkout), "
        "Autentikasi (/auth), Admin (/admin), dan Super Admin (/super-admin). Berikut deskripsi tiap controller dan fungsi:"
    )
    add_styled_table(
        doc,
        ["File Controller", "Daftar Function Utama", "Deskripsi Aksi & Logika Script"],
        BACKEND_FUNCTIONS,
        [1.55, 2.1, 2.62],
    )

    add_heading_2(doc, "6.2 File Halaman & Store Frontend (frontend/src/)")
    doc.add_paragraph(
        "Antarmuka dibangun dengan React 19, React Router v7 (lazy-loaded di App.jsx), serta manajemen state "
        "Zustand (authStore, cartStore, settingsStore). Berikut deskripsi halaman dan fungsi aksi setiap script:"
    )
    add_styled_table(
        doc,
        ["File Halaman / Store", "Daftar Function Utama", "Deskripsi Aksi & Peran UI"],
        FRONTEND_FUNCTIONS,
        [1.55, 2.1, 2.62],
    )

    # BAB 7: RENCANA PRESENTASI 10 MENIT
    add_heading_1(doc, "7. Rencana Presentasi PKL (Durasi 10 Menit — 8 Slide)")
    doc.add_paragraph(
        "Materi presentasi diringkas menjadi tepat 8 slide pada PRESENTASI_PKL_MITRAXNINE_SABIL.pptx dengan "
        "pembagian waktu 10 menit penuh agar penyampaian di depan penguji/pembimbing berjalan efektif:"
    )
    add_styled_table(
        doc,
        ["Slide", "Alokasi Waktu", "Judul / Topik Slide", "Fokus Penjelasan Presenter"],
        SLIDE_PLAN_ROWS,
        [0.75, 1.0, 2.0, 2.52],
    )

    doc.save(DOCX_OUT)
    shutil.copy2(DOCX_OUT, os.path.join(KUMPUL_DIR, os.path.basename(DOCX_OUT)))
    print(f"[OK] DOCX PRD berhasil dibuat: {DOCX_OUT}")


# ==============================================================================
# HELPER PDF (REPORTLAB)
# ==============================================================================
class PrdCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self._draw_chrome(total)
            super().showPage()
        super().save()

    def _draw_chrome(self, total):
        self.saveState()
        if self._pageNumber > 1:
            self.setFont("Helvetica", 7.5)
            self.setFillColor(colors.HexColor("#64748b"))
            self.drawString(42, 808, "PRD Projek PKL — MitraXNine (Business Center SMK Negeri 9 Semarang)")
            self.drawRightString(553, 808, "Rudie Sabilillah Azwan Murti | XII PPLG")
            self.setStrokeColor(colors.HexColor("#cbd5e1"))
            self.setLineWidth(0.5)
            self.line(42, 802, 553, 802)

        self.setStrokeColor(colors.HexColor("#cbd5e1"))
        self.setLineWidth(0.5)
        self.line(42, 42, 553, 42)
        self.setFont("Helvetica", 7.5)
        self.setFillColor(colors.HexColor("#64748b"))
        self.drawString(42, 29, "Product Requirements Document (PRD) Projek PKL — SMK Negeri 9 Semarang")
        self.drawRightString(553, 29, f"Halaman {self._pageNumber} dari {total}")
        self.restoreState()


def rl_table(headers, rows, col_widths, body_style):
    hdr_style = ParagraphStyle("TH", parent=body_style, fontName="Helvetica-Bold", fontSize=8, leading=10.5, textColor=colors.white)
    cell_bold = ParagraphStyle("TCB", parent=body_style, fontName="Helvetica-Bold", fontSize=7.5, leading=10, textColor=colors.HexColor("#0f172a"))
    cell_reg = ParagraphStyle("TCR", parent=body_style, fontName="Helvetica", fontSize=7.5, leading=10, textColor=colors.HexColor("#334155"))

    data = [[Paragraph(h, hdr_style) for h in headers]]
    for row in rows:
        r_cells = []
        for idx, val in enumerate(row):
            st = cell_bold if idx == 0 else cell_reg
            safe_val = str(val).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            r_cells.append(Paragraph(safe_val, st))
        data.append(r_cells)

    tbl = Table(data, colWidths=col_widths, repeatRows=1)
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0f172a")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#f8fafc"), colors.white]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    return tbl


def rl_image(path, max_w, max_h):
    im = Image.open(path)
    ratio = min(max_w / im.width, max_h / im.height)
    return RLImage(path, width=im.width * ratio, height=im.height * ratio)


def rl_code_box(code_str, width=510):
    s_code = ParagraphStyle("Code", fontName="Courier", fontSize=6.8, leading=9.3, textColor=colors.HexColor("#0f172a"))
    tbl = Table([[Preformatted(code_str, s_code)]], colWidths=[width])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f1f5f9")),
        ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#cbd5e1")),
        ("LINEBEFORE", (0, 0), (0, -1), 2.5, colors.HexColor("#0284c7")),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ]))
    return tbl


def build_pdf():
    doc = SimpleDocTemplate(
        PDF_OUT,
        pagesize=A4,
        leftMargin=42,
        rightMargin=42,
        topMargin=46,
        bottomMargin=50,
        title="PRD Projek PKL - MitraXNine",
        author="Rudie Sabilillah Azwan Murti",
        subject="Product Requirements Document Projek PKL XII PPLG",
    )

    styles = getSampleStyleSheet()
    s_badge = ParagraphStyle("Badge", fontName="Helvetica-Bold", fontSize=9, leading=12, textColor=colors.HexColor("#0284c7"), alignment=1, spaceAfter=4)
    s_title = ParagraphStyle("Title", fontName="Helvetica-Bold", fontSize=20, leading=25, textColor=colors.HexColor("#0f172a"), alignment=1, spaceAfter=6)
    s_sub = ParagraphStyle("Sub", fontName="Helvetica", fontSize=10.5, leading=14, textColor=colors.HexColor("#475569"), alignment=1, spaceAfter=14)
    s_h1 = ParagraphStyle("H1", fontName="Helvetica-Bold", fontSize=13, leading=17, textColor=colors.HexColor("#0284c7"), spaceBefore=10, spaceAfter=6, keepWithNext=True)
    s_h2 = ParagraphStyle("H2", fontName="Helvetica-Bold", fontSize=10.5, leading=14, textColor=colors.HexColor("#0f172a"), spaceBefore=8, spaceAfter=4, keepWithNext=True)
    s_body = ParagraphStyle("Body", fontName="Helvetica", fontSize=8.8, leading=12.5, textColor=colors.HexColor("#334155"), spaceAfter=6)
    s_cap = ParagraphStyle("Cap", fontName="Helvetica-Oblique", fontSize=7.8, leading=10, textColor=colors.HexColor("#64748b"), alignment=1, spaceBefore=3, spaceAfter=8)
    s_code = ParagraphStyle("Code", fontName="Courier", fontSize=6.8, leading=9.2, textColor=colors.HexColor("#0f172a"), backColor=colors.HexColor("#f1f5f9"), borderColor=colors.HexColor("#cbd5e1"), borderWidth=0.5, borderPadding=6, spaceAfter=8)

    story = []

    # COVER PAGE
    story.append(Spacer(1, 18))
    story.append(Paragraph("DOKUMEN SPESIFIKASI PRODUK &amp; ARSITEKTUR SISTEM", s_badge))
    story.append(Paragraph("PRODUCT REQUIREMENTS DOCUMENT (PRD)<br/>PROJEK PRAKTIK KERJA LAPANGAN (PKL)", s_title))
    story.append(Paragraph("MitraXNine (mitrax9.com) — E-Commerce &amp; Manajemen Order<br/>Business Center (BC) SMK Negeri 9 Semarang", s_sub))

    # Metric Banner
    m_tbl = Table([[
        Paragraph("<b>ARSITEKTUR</b><br/><font color='#0284c7' size='10'><b>Laravel 12 + React 19</b></font><br/><font size='7' color='#64748b'>SPA + REST API + Sanctum</font>", ParagraphStyle("M1", alignment=1)),
        Paragraph("<b>BASIS DATA</b><br/><font color='#059669' size='10'><b>17 Tabel Inti</b></font><br/><font size='7' color='#64748b'>SQLite WAL + Indeks</font>", ParagraphStyle("M2", alignment=1)),
        Paragraph("<b>REAL-TIME &amp; AMAN</b><br/><font color='#7c3aed' size='10'><b>Reverb + Turnstile</b></font><br/><font size='7' color='#64748b'>Web Push VAPID &amp; Audit</font>", ParagraphStyle("M3", alignment=1)),
    ]], colWidths=[170, 170, 170])
    m_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f8fafc")),
        ("BOX", (0, 0), (-1, -1), 0.75, colors.HexColor("#cbd5e1")),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#e2e8f0")),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(m_tbl)
    story.append(Spacer(1, 12))
    story.append(rl_table(["Atribut Projek", "Keterangan Resmi"], META_INFO, [155, 355], s_body))
    story.append(Spacer(1, 10))
    story.append(Paragraph(
        "<b>Ringkasan Eksekutif:</b> MitraXNine adalah platform web e-commerce dan manajemen order yang "
        "dikembangkan untuk mendigitalkan operasional Business Center (BC) SMK Negeri 9 Semarang. Sistem ini "
        "menggantikan pencatatan pesanan manual dengan katalog terstruktur, pre-order, checkout tunai (dengan "
        "validasi nominal dan kembalian otomatis), integrasi WhatsApp/QRIS COD, notifikasi pesanan real-time "
        "via Laravel Reverb &amp; Web Push VAPID, serta dasbor analitik penjualan.",
        s_body
    ))

    # BAB 1: MIND MAP
    story.append(PageBreak())
    story.append(Paragraph("1. Konsep Sistem Projek (Mind Map / XMind)", s_h1))
    story.append(Paragraph(
        "Konsep sistem dipetakan ke dalam 4 pilar: Aktor &amp; Hak Akses, Modul Pelanggan (Storefront), "
        "Modul Admin &amp; Operasional, serta Arsitektur &amp; Keamanan. Berkas mind map asli turut disertakan "
        "dalam format XMind (<code>MindMap_Sistem_MitraXNine.xmind</code>).",
        s_body
    ))
    story.append(rl_image(os.path.join(DIAG_DIR, "01_mindmap_sistem_mitraxnine.png"), 510, 320))
    story.append(Paragraph("Gambar 1.1: Mind Map Konsep Sistem MitraXNine", s_cap))

    # BAB 2: FLOWCHART
    story.append(Paragraph("2. Alur Flowchart Web &amp; Aplikasi", s_h1))
    story.append(Paragraph("2.1 Flowchart Alur Pengguna (Pelanggan)", s_h2))
    story.append(rl_image(os.path.join(DIAG_DIR, "02_flowchart_pelanggan_mitraxnine.png"), 510, 325))
    story.append(Paragraph("Gambar 2.1: Flowchart Alur Pelanggan dari Katalog hingga Pelacakan &amp; Live Chat", s_cap))

    story.append(PageBreak())
    story.append(Paragraph("2.2 Flowchart Alur Admin &amp; Super Admin", s_h2))
    story.append(rl_image(os.path.join(DIAG_DIR, "03_flowchart_admin_mitraxnine.png"), 510, 305))
    story.append(Paragraph("Gambar 2.2: Flowchart Alur Autentikasi, Middleware Device Guard, dan 4 Modul Admin", s_cap))

    # BAB 3: KEUNGGULAN
    story.append(Paragraph("3. Keunggulan Sistem Dibanding Sistem Sejenisnya", s_h1))
    story.append(rl_table(
        ["Aspek Sistem", "Manual (WA/Kertas)", "Marketplace/POS Umum", "Keunggulan MitraXNine"],
        KEUNGGULAN_ROWS,
        [95, 110, 120, 185],
        s_body
    ))

    # BAB 4 & 5: TAHAPAN, DATABASE & KONEKSI
    story.append(PageBreak())
    story.append(Paragraph("4. Tahapan Pengerjaan Projek (SDLC)", s_h1))
    story.append(rl_table(["Tahap", "Fase Pengerjaan", "Aktivitas &amp; Keluaran Utama"], TAHAPAN_ROWS, [55, 145, 310], s_body))

    story.append(Paragraph("5. Sintak Pembuatan Database &amp; File Koneksi", s_h1))
    story.append(Paragraph("5.1 Struktur Tabel Basis Data (Laravel Migrations &amp; DDL)", s_h2))
    story.append(rl_table(["Tabel", "Kolom Utama &amp; Relasi", "Peran dalam Sistem"], DB_TABLES, [105, 205, 200], s_body))

    story.append(PageBreak())
    story.append(Paragraph("5.2 Sintak SQL Pembuatan Tabel Inti", s_h2))
    story.append(rl_code_box(SQL_DDL_SNIPPET))
    story.append(Spacer(1, 8))

    story.append(Paragraph("5.3 File Koneksi Backend (config/database.php &amp; AppServiceProvider.php)", s_h2))
    story.append(rl_code_box(BACKEND_CONN_SNIPPET))
    story.append(Spacer(1, 8))

    story.append(Paragraph("5.4 File Koneksi Frontend (src/lib/api.js &amp; src/lib/echo.js)", s_h2))
    story.append(rl_code_box(FRONTEND_CONN_SNIPPET))

    # BAB 6: FILE HALAMAN, AKSI & PENJELASAN FUNCTION
    story.append(PageBreak())
    story.append(Paragraph("6. File Halaman, Aksi &amp; Penjelasan Function Script", s_h1))
    story.append(Paragraph("6.1 Controller API Backend (backend/app/Http/Controllers/Api/)", s_h2))
    story.append(rl_table(["File Controller", "Function Utama", "Deskripsi Aksi Script"], BACKEND_FUNCTIONS, [132, 160, 218], s_body))

    story.append(PageBreak())
    story.append(Paragraph("6.2 Halaman Frontend &amp; State Store (frontend/src/)", s_h2))
    story.append(rl_table(["File Halaman / Store", "Function Utama", "Deskripsi Aksi &amp; UI"], FRONTEND_FUNCTIONS, [132, 160, 218], s_body))

    story.append(Paragraph("7. Rencana Presentasi PKL (10 Menit — 8 Slide)", s_h1))
    story.append(rl_table(["Slide", "Durasi", "Topik Slide", "Fokus Penjelasan Presenter"], SLIDE_PLAN_ROWS, [50, 55, 155, 250], s_body))

    doc.build(story, canvasmaker=PrdCanvas)
    shutil.copy2(PDF_OUT, os.path.join(KUMPUL_DIR, os.path.basename(PDF_OUT)))
    print(f"[OK] PDF PRD berhasil dibuat: {PDF_OUT}")


if __name__ == "__main__":
    build_docx()
    build_pdf()
