#!/usr/bin/env python3
"""
Generator Slide Presentasi PKL MitraXNine (Tepat 8 Slide - Durasi 10 Menit)
Menghasilkan:
1. PRESENTASI_PKL_MITRAXNINE_SABIL.pptx (8 Slide 16:9 + Speaker Notes 10 Menit)
2. PRESENTASI_PKL_MITRAXNINE_SABIL.pdf  (8 Halaman Landscape A4 via ReportLab)
"""
import os
import shutil
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image as RLImage, Table, TableStyle, PageBreak, Preformatted
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOK_DIR = os.path.join(BASE_DIR, "dokumen")
DIAG_DIR = os.path.join(DOK_DIR, "diagrams")
KUMPUL_DIR = os.path.join(BASE_DIR, "Yang Dikumpulin")

os.makedirs(DOK_DIR, exist_ok=True)
os.makedirs(KUMPUL_DIR, exist_ok=True)

PPTX_OUT = os.path.join(DOK_DIR, "PRESENTASI_PKL_MITRAXNINE_SABIL.pptx")
PDF_OUT = os.path.join(DOK_DIR, "PRESENTASI_PKL_MITRAXNINE_SABIL.pdf")

# Palet Warna Bersih (Executive White Canvas + Sapphire/Emerald/Violet/Amber Accents)
C_WHITE = RGBColor(255, 255, 255)
C_BG_CARD = RGBColor(248, 250, 252)
C_BORDER = RGBColor(226, 232, 240)
C_TEXT = RGBColor(15, 23, 42)
C_MUTED = RGBColor(100, 116, 139)

THEMES = {
    "sky":     {"pri": RGBColor(2, 132, 199),  "bg": RGBColor(224, 242, 254), "bd": RGBColor(186, 230, 253), "tx": RGBColor(3, 105, 161)},
    "emerald": {"pri": RGBColor(5, 150, 105),  "bg": RGBColor(209, 250, 229), "bd": RGBColor(167, 243, 208), "tx": RGBColor(4, 120, 87)},
    "violet":  {"pri": RGBColor(124, 58, 237), "bg": RGBColor(237, 233, 254), "bd": RGBColor(221, 214, 254), "tx": RGBColor(109, 40, 217)},
    "amber":   {"pri": RGBColor(217, 119, 6),  "bg": RGBColor(254, 243, 199), "bd": RGBColor(253, 230, 138), "tx": RGBColor(180, 83, 9)},
}

PDF_TH = {
    "sky":     {"pri": colors.HexColor("#0284c7"), "bg": colors.HexColor("#e0f2fe"), "bd": colors.HexColor("#bae6fd"), "tx": colors.HexColor("#0369a1")},
    "emerald": {"pri": colors.HexColor("#059669"), "bg": colors.HexColor("#d1fae5"), "bd": colors.HexColor("#a7f3d0"), "tx": colors.HexColor("#047857")},
    "violet":  {"pri": colors.HexColor("#7c3aed"), "bg": colors.HexColor("#ede9fe"), "bd": colors.HexColor("#ddd6fe"), "tx": colors.HexColor("#6d28d9")},
    "amber":   {"pri": colors.HexColor("#d97706"), "bg": colors.HexColor("#fef3c7"), "bd": colors.HexColor("#fde68a"), "tx": colors.HexColor("#b45309")},
}

# ==============================================================================
# DATA 8 SLIDE PRESENTASI (TOTAL 10 MENIT)
# ==============================================================================
SLIDES_META = [
    {
        "num": "01 / 08",
        "dur": "01:00",
        "theme": "sky",
        "category": "PRESENTASI PROJEK PKL • XII PPLG • SMKN 9 SEMARANG",
        "title": "MitraXNine (mitrax9.com)",
        "subtitle": "Product Requirements Document (PRD) & Arsitektur Sistem\nAplikasi E-Commerce & Manajemen Order Business Center SMKN 9 Semarang",
        "notes": "[Alokasi: 01:00] Salam pembuka. Perkenalkan saya Rudie Sabilillah Azwan Murti dari XII PPLG SMK Negeri 9 Semarang. Pada presentasi berdurasi 10 menit dalam 8 slide ini, saya memaparkan PRD Projek PKL MitraXNine (mitrax9.com), yaitu sistem e-commerce dan manajemen order untuk Business Center SMK Negeri 9 Semarang yang dibangun menggunakan Laravel 12, React 19, dan SQLite WAL."
    },
    {
        "num": "02 / 08",
        "dur": "01:00",
        "theme": "emerald",
        "category": "KONSEP SISTEM (MIND MAP / XMIND)",
        "title": "Konsep Sistem Proyek Menggunakan Mind Map",
        "subtitle": "Pemecahan masalah operasional manual BC SMKN 9 Semarang ke dalam 4 pilar sistem terintegrasi",
        "notes": "[Alokasi: 01:00] Sebelum menulis kode, kami memetakan kebutuhan Business Center yang sebelumnya mengandalkan pencatatan manual WhatsApp ke dalam Mind Map (tersedia file .xmind asli). Konsep dibagi menjadi 4 cabang utama: Aktor & Hak Akses (4 peran), Modul Storefront Pelanggan, Modul Admin & Operasional, serta Arsitektur & Keamanan Zero-Trust."
    },
    {
        "num": "03 / 08",
        "dur": "01:30",
        "theme": "violet",
        "category": "ALUR FLOWCHART WEB & APLIKASI",
        "title": "Flowchart Alur Pelanggan & Admin Sistem",
        "subtitle": "Alur belanja tervalidasi hingga pelacakan real-time serta kontrol keamanan tiga lapis untuk Admin",
        "notes": "[Alokasi: 01:30] Flowchart kiri menunjukkan alur pelanggan: cek maintenance, jelajah katalog & varian, keranjang bersegel integritas, verifikasi Turnstile, pembayaran CASH (hitung kembalian) atau WA/QRIS, transaksi atomik DB, hingga lacak kode ORD dan live chat. Flowchart kanan menunjukkan alur Admin melalui Auth Sanctum, RoleMiddleware, dan Device Guard untuk kelola pesanan, katalog WebP, dan laporan."
    },
    {
        "num": "04 / 08",
        "dur": "01:00",
        "theme": "amber",
        "category": "KEUNGGULAN KOMPETITIF SISTEM",
        "title": "Keunggulan MitraXNine Dibanding Sistem Sejenis",
        "subtitle": "Dirancang spesifik untuk alur Business Center sekolah dengan real-time push dan efisiensi VPS",
        "notes": "[Alokasi: 01:00] Dibanding pencatatan manual atau POS umum, MitraXNine unggul pada: 1) Notifikasi order instan via WebSocket Laravel Reverb & Web Push VAPID tanpa aplikasi native; 2) Dukungan Pre-Order dan input cash_nominal dengan kembalian otomatis serta QRIS COD; 3) Keamanan Cloudflare Turnstile & pencabutan device admin; 4) Ringan berjalan pada SQLite WAL di VPS 1GB tanpa biaya komisi per transaksi."
    },
    {
        "num": "05 / 08",
        "dur": "01:30",
        "theme": "sky",
        "category": "TAHAPAN PENGERJAAN & SINTAK DATABASE",
        "title": "Tahapan SDLC & Sintak Pembuatan Database",
        "subtitle": "6 fase pengembangan proyek dan skema relasional 17 tabel inti dengan Foreign Key & indeks query",
        "notes": "[Alokasi: 01:30] Proyek dikerjakan dalam 6 fase SDLC mulai analisis BC hingga deployment. Skema database dirancang lewat Laravel Migrations menjadi 17 tabel inti seperti users, partners, categories, products, product_variants, coupons, events, orders, order_items, dan admin_devices. Relasi menggunakan Foreign Key CASCADE/SET NULL serta indeks komposit seperti idx_products_available_name."
    },
    {
        "num": "06 / 08",
        "dur": "01:30",
        "theme": "emerald",
        "category": "FILE KONEKSI & CONTROLLER BACKEND",
        "title": "Koneksi Basis Data, API & Fungsi Backend",
        "subtitle": "Konfigurasi SQLite WAL di config/database.php, interceptor Axios di lib/api.js, dan API Controller",
        "notes": "[Alokasi: 01:30] Koneksi backend berada di config/database.php dan AppServiceProvider::boot() yang mengaktifkan PRAGMA WAL, busy_timeout 30 detik, dan mmap 256MB. Koneksi frontend memakai lib/api.js (menyisipkan token Sanctum, header ID perangkat, dan cache SWR) serta lib/echo.js (Reverb). Seluruh aksi ditangani Controller seperti AuthController::login, CatalogController::products, CheckoutController::store, OrderController::updateStatus, dan ReportController::analytics."
    },
    {
        "num": "07 / 08",
        "dur": "01:30",
        "theme": "violet",
        "category": "FILE HALAMAN FRONTEND & FUNGSI SCRIPT",
        "title": "Pemetaan Halaman React & Fungsi Aksi Script",
        "subtitle": "Routing guard App.jsx, state Zustand, serta aksi pada halaman Pelanggan dan Dashboard Admin",
        "notes": "[Alokasi: 01:30] Di sisi frontend, App.jsx mengatur lazy route dan guard akses (CustomerMaintenanceGuard, AdminGuard, SuperAdminGuard). State login dan keranjang dikelola oleh useAuthStore dan useCartStore. Halaman pelanggan (CatalogPage, ProductPage, CheckoutPage, OrderTrackingPage) menangani filter, varian, Turnstile, dan live chat. Halaman admin (DashboardPage, OrdersPage, ProductFormPage, ReportsPage, LogsPage) menangani status order, kompresi WebP, analitik XLSX/PDF, dan kontrol perangkat."
    },
    {
        "num": "08 / 08",
        "dur": "01:00",
        "theme": "sky",
        "category": "KEAMANAN, PENGUJIAN & PENUTUP",
        "title": "Keamanan Zero-Trust, Verifikasi & Penutup",
        "subtitle": "Kesiapan operasional produksi di https://mitrax9.com dan rekapitulasi durasi presentasi 10 menit",
        "notes": "[Alokasi: 01:00] Sebagai penutup, MitraXNine menerapkan proteksi SQL injection via Eloquent/PDO, header keamanan CSP, Turnstile, hash keranjang, serta audit log perangkat. Sistem telah berjalan stabil di produksi mitrax9.com. Seluruh berkas PRD (DOCX, PDF), XMind, dan PPTX siap dikumpulkan dalam arsip RAR. Terima kasih, silakan jika ada pertanyaan."
    },
]


# ==============================================================================
# HELPER PPTX
# ==============================================================================
def add_bg_and_chrome_pptx(slide, meta, prs):
    th = THEMES[meta["theme"]]
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = C_WHITE
    bg.line.fill.background()

    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.07))
    bar.fill.solid()
    bar.fill.fore_color.rgb = th["pri"]
    bar.line.fill.background()

    foot_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.65), Inches(6.98), Inches(12.03), Pt(1))
    foot_line.fill.solid()
    foot_line.fill.fore_color.rgb = C_BORDER
    foot_line.line.fill.background()

    tf_l = slide.shapes.add_textbox(Inches(0.65), Inches(7.04), Inches(6.5), Inches(0.3)).text_frame
    p_l = tf_l.paragraphs[0]
    p_l.text = "PRD Projek PKL — MitraXNine (Business Center SMK Negeri 9 Semarang)"
    p_l.font.name = "Segoe UI"
    p_l.font.size = Pt(8)
    p_l.font.color.rgb = C_MUTED

    tf_r = slide.shapes.add_textbox(Inches(7.5), Inches(7.04), Inches(5.18), Inches(0.3)).text_frame
    p_r = tf_r.paragraphs[0]
    p_r.text = f"Rudie Sabilillah Azwan Murti (XII PPLG)  •  Durasi {meta['dur']}  •  {meta['num']}"
    p_r.alignment = PP_ALIGN.RIGHT
    p_r.font.name = "Segoe UI"
    p_r.font.size = Pt(8)
    p_r.font.color.rgb = C_MUTED


def add_header_pptx(slide, meta):
    th = THEMES[meta["theme"]]
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.65), Inches(0.26), Inches(4.5), Inches(0.28))
    pill.fill.solid()
    pill.fill.fore_color.rgb = th["bg"]
    pill.line.color.rgb = th["bd"]
    p_p = pill.text_frame.paragraphs[0]
    p_p.text = f"● {meta['category']}"
    p_p.font.name = "Segoe UI"
    p_p.font.size = Pt(8)
    p_p.font.bold = True
    p_p.font.color.rgb = th["tx"]
    p_p.alignment = PP_ALIGN.CENTER

    num_p = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(11.15), Inches(0.26), Inches(1.53), Inches(0.28))
    num_p.fill.solid()
    num_p.fill.fore_color.rgb = C_BG_CARD
    num_p.line.color.rgb = C_BORDER
    p_n = num_p.text_frame.paragraphs[0]
    p_n.text = f"{meta['num']} ({meta['dur']})"
    p_n.font.name = "Segoe UI"
    p_n.font.size = Pt(8)
    p_n.font.bold = True
    p_n.font.color.rgb = C_TEXT
    p_n.alignment = PP_ALIGN.CENTER

    tb_t = slide.shapes.add_textbox(Inches(0.65), Inches(0.58), Inches(12.0), Inches(0.42))
    p_t = tb_t.text_frame.paragraphs[0]
    p_t.text = meta["title"]
    p_t.font.name = "Segoe UI"
    p_t.font.size = Pt(21)
    p_t.font.bold = True
    p_t.font.color.rgb = C_TEXT

    tb_s = slide.shapes.add_textbox(Inches(0.65), Inches(1.00), Inches(12.0), Inches(0.30))
    p_s = tb_s.text_frame.paragraphs[0]
    p_s.text = meta["subtitle"]
    p_s.font.name = "Segoe UI"
    p_s.font.size = Pt(10)
    p_s.font.color.rgb = C_MUTED

    div = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.65), Inches(1.36), Inches(12.03), Pt(1))
    div.fill.solid()
    div.fill.fore_color.rgb = C_BORDER
    div.line.fill.background()


def add_accent_card_pptx(slide, x, y, w, h, num_str, title, body, th):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    card.fill.solid()
    card.fill.fore_color.rgb = C_BG_CARD
    card.line.color.rgb = C_BORDER
    card.line.width = Pt(1)

    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Inches(0.07), h)
    strip.fill.solid()
    strip.fill.fore_color.rgb = th["pri"]
    strip.line.fill.background()

    nb = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x + Inches(0.16), y + Inches(0.11), Inches(0.42), Inches(0.24))
    nb.fill.solid()
    nb.fill.fore_color.rgb = th["bg"]
    nb.line.color.rgb = th["bd"]
    p_nb = nb.text_frame.paragraphs[0]
    p_nb.text = num_str
    p_nb.font.name = "Segoe UI"
    p_nb.font.size = Pt(8)
    p_nb.font.bold = True
    p_nb.font.color.rgb = th["tx"]
    p_nb.alignment = PP_ALIGN.CENTER

    tb_t = slide.shapes.add_textbox(x + Inches(0.66), y + Inches(0.07), w - Inches(0.8), Inches(0.28))
    p_t = tb_t.text_frame.paragraphs[0]
    p_t.text = title
    p_t.font.name = "Segoe UI"
    p_t.font.size = Pt(10)
    p_t.font.bold = True
    p_t.font.color.rgb = C_TEXT

    tb_b = slide.shapes.add_textbox(x + Inches(0.16), y + Inches(0.36), w - Inches(0.28), h - Inches(0.40))
    tf_b = tb_b.text_frame
    tf_b.word_wrap = True
    p_b = tf_b.paragraphs[0]
    p_b.text = body
    p_b.font.name = "Segoe UI"
    p_b.font.size = Pt(8.5)
    p_b.font.color.rgb = C_MUTED


def add_window_image_pptx(slide, x, y, w, h, url, tag, img_path, caption, th):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    box.fill.solid()
    box.fill.fore_color.rgb = C_BG_CARD
    box.line.color.rgb = RGBColor(203, 213, 225)
    box.line.width = Pt(1)

    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, Inches(0.32))
    hdr.fill.solid()
    hdr.fill.fore_color.rgb = RGBColor(241, 245, 249)
    hdr.line.color.rgb = RGBColor(203, 213, 225)

    for idx, dc in enumerate([RGBColor(239, 68, 68), RGBColor(245, 158, 11), RGBColor(16, 185, 129)]):
        dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(0.12 + idx * 0.15), y + Inches(0.10), Inches(0.10), Inches(0.10))
        dot.fill.solid()
        dot.fill.fore_color.rgb = dc
        dot.line.fill.background()

    tb_u = slide.shapes.add_textbox(x + Inches(0.62), y + Inches(0.04), w - Inches(2.2), Inches(0.24))
    p_u = tb_u.text_frame.paragraphs[0]
    p_u.text = url
    p_u.font.name = "Segoe UI"
    p_u.font.size = Pt(7.5)
    p_u.font.color.rgb = C_MUTED

    tag_b = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x + w - Inches(1.55), y + Inches(0.05), Inches(1.42), Inches(0.22))
    tag_b.fill.solid()
    tag_b.fill.fore_color.rgb = th["bg"]
    tag_b.line.color.rgb = th["bd"]
    p_tb = tag_b.text_frame.paragraphs[0]
    p_tb.text = tag
    p_tb.font.name = "Segoe UI"
    p_tb.font.size = Pt(7)
    p_tb.font.bold = True
    p_tb.font.color.rgb = th["tx"]
    p_tb.alignment = PP_ALIGN.CENTER

    if os.path.exists(img_path):
        im = Image.open(img_path)
        max_w = (w / Inches(1)) - 0.24
        max_h = (h / Inches(1)) - 0.72
        ratio = min(max_w / im.width, max_h / im.height)
        fw, fh = im.width * ratio, im.height * ratio
        ix = x + (w - Inches(fw)) / 2
        iy = y + Inches(0.36) + (Inches(max_h) - Inches(fh)) / 2
        slide.shapes.add_picture(img_path, ix, iy, width=Inches(fw), height=Inches(fh))

    tb_c = slide.shapes.add_textbox(x + Inches(0.1), y + h - Inches(0.32), w - Inches(0.2), Inches(0.28))
    p_c = tb_c.text_frame.paragraphs[0]
    p_c.text = caption
    p_c.alignment = PP_ALIGN.CENTER
    p_c.font.name = "Segoe UI"
    p_c.font.size = Pt(8)
    p_c.font.italic = True
    p_c.font.color.rgb = C_MUTED


def add_code_panel_pptx(slide, x, y, w, h, title, code_text, th):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    box.fill.solid()
    box.fill.fore_color.rgb = RGBColor(15, 23, 42)
    box.line.color.rgb = th["pri"]
    box.line.width = Pt(1.2)

    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, Inches(0.34))
    hdr.fill.solid()
    hdr.fill.fore_color.rgb = RGBColor(30, 41, 59)
    hdr.line.fill.background()
    p_h = hdr.text_frame.paragraphs[0]
    p_h.text = f"  {title}"
    p_h.font.name = "Segoe UI"
    p_h.font.size = Pt(9)
    p_h.font.bold = True
    p_h.font.color.rgb = RGBColor(125, 211, 252)

    tb = slide.shapes.add_textbox(x + Inches(0.15), y + Inches(0.40), w - Inches(0.3), h - Inches(0.48))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, line in enumerate(code_text.strip().splitlines()):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.font.name = "Consolas"
        p.font.size = Pt(7.8)
        p.font.color.rgb = RGBColor(226, 232, 240)
        p.space_after = Pt(1.5)


def generate_pptx():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    prs.core_properties.title = "Presentasi PRD Projek PKL - MitraXNine (10 Menit / 8 Slide)"
    prs.core_properties.author = "Rudie Sabilillah Azwan Murti"
    prs.core_properties.last_modified_by = "Rudie Sabilillah Azwan Murti"
    prs.core_properties.comments = ""

    blank = prs.slide_layouts[6]
    p_mindmap = os.path.join(DIAG_DIR, "01_mindmap_sistem_mitraxnine.png")
    p_flow_cust = os.path.join(DIAG_DIR, "02_flowchart_pelanggan_mitraxnine.png")
    p_flow_adm = os.path.join(DIAG_DIR, "03_flowchart_admin_mitraxnine.png")

    # ------------------------------------------------------------------
    # SLIDE 1: COVER & IDENTITAS
    # ------------------------------------------------------------------
    m0 = SLIDES_META[0]
    th0 = THEMES[m0["theme"]]
    s1 = prs.slides.add_slide(blank)
    add_bg_and_chrome_pptx(s1, m0, prs)
    s1.notes_slide.notes_text_frame.text = m0["notes"]

    pill = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.65), Inches(0.35), Inches(5.1), Inches(0.30))
    pill.fill.solid()
    pill.fill.fore_color.rgb = th0["bg"]
    pill.line.color.rgb = th0["bd"]
    p_tp = pill.text_frame.paragraphs[0]
    p_tp.text = f"● {m0['category']}"
    p_tp.font.name = "Segoe UI"
    p_tp.font.size = Pt(8.5)
    p_tp.font.bold = True
    p_tp.font.color.rgb = th0["tx"]
    p_tp.alignment = PP_ALIGN.CENTER

    tb_t = s1.shapes.add_textbox(Inches(0.65), Inches(0.75), Inches(5.7), Inches(1.25))
    tf_t = tb_t.text_frame
    tf_t.word_wrap = True
    p_t = tf_t.paragraphs[0]
    p_t.text = "PRD Projek PKL:\nMitraXNine"
    p_t.font.name = "Segoe UI"
    p_t.font.size = Pt(30)
    p_t.font.bold = True
    p_t.font.color.rgb = C_TEXT

    tb_s = s1.shapes.add_textbox(Inches(0.65), Inches(2.00), Inches(5.7), Inches(0.65))
    tf_s = tb_s.text_frame
    tf_s.word_wrap = True
    p_s = tf_s.paragraphs[0]
    p_s.text = "Aplikasi Web E-Commerce & Manajemen Order Business Center (BC) SMK Negeri 9 Semarang (https://mitrax9.com)"
    p_s.font.name = "Segoe UI"
    p_s.font.size = Pt(10)
    p_s.font.color.rgb = C_MUTED

    metrics = [
        ("Laravel 12 + React 19", "REST API & SPA PWA", "sky"),
        ("17 Tabel Relasional", "SQLite WAL Mode", "emerald"),
        ("Reverb + Turnstile", "Real-Time & Aman", "violet"),
    ]
    for i, (mv, ms, mk) in enumerate(metrics):
        mt = THEMES[mk]
        mc = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.65 + i * 1.94), Inches(2.75), Inches(1.82), Inches(0.76))
        mc.fill.solid()
        mc.fill.fore_color.rgb = mt["bg"]
        mc.line.color.rgb = mt["bd"]
        tf_m = mc.text_frame
        tf_m.word_wrap = True
        p1 = tf_m.paragraphs[0]
        p1.text = mv
        p1.font.name = "Segoe UI"
        p1.font.size = Pt(9.5)
        p1.font.bold = True
        p1.font.color.rgb = mt["tx"]
        p1.alignment = PP_ALIGN.CENTER
        p2 = tf_m.add_paragraph()
        p2.text = ms
        p2.font.name = "Segoe UI"
        p2.font.size = Pt(7.5)
        p2.font.color.rgb = C_MUTED
        p2.alignment = PP_ALIGN.CENTER

    id_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.65), Inches(3.70), Inches(5.7), Inches(3.05))
    id_card.fill.solid()
    id_card.fill.fore_color.rgb = C_BG_CARD
    id_card.line.color.rgb = C_BORDER
    id_hdr = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.65), Inches(3.70), Inches(5.7), Inches(0.34))
    id_hdr.fill.solid()
    id_hdr.fill.fore_color.rgb = RGBColor(241, 245, 249)
    id_hdr.line.color.rgb = C_BORDER
    p_ih = id_hdr.text_frame.paragraphs[0]
    p_ih.text = "IDENTITAS PENYUSUN & PROJEK PKL"
    p_ih.font.name = "Segoe UI"
    p_ih.font.size = Pt(8.5)
    p_ih.font.bold = True
    p_ih.font.color.rgb = th0["tx"]
    p_ih.alignment = PP_ALIGN.CENTER

    id_rows = [
        ("Nama Siswa", "Rudie Sabilillah Azwan Murti (Sabil)"),
        ("Rekan Tim", "Zidan Fathul Hakim"),
        ("Kelas / Jurusan", "XII PPLG — SMK Negeri 9 Semarang"),
        ("Lokasi PKL", "Business Center (BC) SMK Negeri 9 Semarang"),
        ("Domain Live", "https://mitrax9.com"),
        ("Format Presentasi", "8 Slide Terstruktur — Durasi 10 Menit"),
    ]
    tb_id = s1.shapes.add_textbox(Inches(0.85), Inches(4.15), Inches(5.3), Inches(2.5))
    tf_id = tb_id.text_frame
    tf_id.word_wrap = True
    for i, (k, v) in enumerate(id_rows):
        p = tf_id.paragraphs[0] if i == 0 else tf_id.add_paragraph()
        p.text = f"{k:<17}: {v}"
        p.font.name = "Segoe UI"
        p.font.size = Pt(9.2)
        p.font.color.rgb = C_TEXT
        p.space_after = Pt(4)

    add_window_image_pptx(
        s1, Inches(6.6), Inches(0.35), Inches(6.08), Inches(6.40),
        "https://mitrax9.com  |  Arsitektur Sistem", "● PRODUKSI AKTIF",
        p_mindmap, "Peta Konsep Sistem E-Commerce & Order BC SMK Negeri 9 Semarang", th0
    )

    # ------------------------------------------------------------------
    # SLIDE 2: KONSEP SISTEM (MIND MAP / XMIND)
    # ------------------------------------------------------------------
    m1 = SLIDES_META[1]
    th1 = THEMES[m1["theme"]]
    s2 = prs.slides.add_slide(blank)
    add_bg_and_chrome_pptx(s2, m1, prs)
    add_header_pptx(s2, m1)
    s2.notes_slide.notes_text_frame.text = m1["notes"]

    s2_cards = [
        ("Masalah Operasional BC Manual", "Pemesanan via chat WhatsApp dan rekap kertas rawan salah hitung kembalian, tanpa pelacakan status real-time, serta sulit memisahkan produk sekolah dan mitra."),
        ("Cabang 1: Aktor & Hak Akses", "4 peran terpisah: Pelanggan Guest (tanpa wajib login), Pelanggan Terdaftar (tier belanja), Admin BC (kelola order/produk), dan Super Admin (audit, device & pengaturan)."),
        ("Cabang 2 & 3: Storefront & Admin", "Storefront mencakup Katalog, Varian JSON, Kupon, Event Flash Sale, Checkout Cash/WA/QRIS. Panel Admin mencakup Dashboard KPI, Kitchen Summary & Laporan XLSX/PDF."),
        ("Cabang 4: Arsitektur & File XMind", "Tersedia file asli MindMap_Sistem_MitraXNine.xmind yang memetakan Laravel 12 API, React 19 PWA, SQLite WAL, WebSocket Reverb, dan Turnstile."),
    ]
    for idx, (ct, cb) in enumerate(s2_cards):
        add_accent_card_pptx(s2, Inches(0.65), Inches(1.52 + idx * 1.32), Inches(5.35), Inches(1.20), f"0{idx+1}", ct, cb, th1)

    add_window_image_pptx(
        s2, Inches(6.25), Inches(1.52), Inches(6.43), Inches(5.20),
        "MindMap_Sistem_MitraXNine.xmind", "● 4 PILAR KONSEP",
        p_mindmap, "Gambar Mind Map Sistem MitraXNine (Diekspor juga sebagai berkas .xmind)", th1
    )

    # ------------------------------------------------------------------
    # SLIDE 3: ALUR FLOWCHART PELANGGAN & ADMIN
    # ------------------------------------------------------------------
    m2 = SLIDES_META[2]
    th2 = THEMES[m2["theme"]]
    s3 = prs.slides.add_slide(blank)
    add_bg_and_chrome_pptx(s3, m2, prs)
    add_header_pptx(s3, m2)
    s3.notes_slide.notes_text_frame.text = m2["notes"]

    add_window_image_pptx(
        s3, Inches(0.65), Inches(1.52), Inches(5.90), Inches(5.25),
        "Alur Pelanggan (Storefront)", "● BUYER FLOW",
        p_flow_cust, "1) Katalog -> Keranjang -> Checkout (Turnstile + CASH/WA/QRIS) -> Track & Live Chat", THEMES["emerald"]
    )
    add_window_image_pptx(
        s3, Inches(6.78), Inches(1.52), Inches(5.90), Inches(5.25),
        "Alur Admin & Super Admin", "● RBAC + DEVICE",
        p_flow_adm, "2) Login -> Middleware role & check.device -> Order, Katalog WebP, Analitik & Audit", th2
    )

    # ------------------------------------------------------------------
    # SLIDE 4: KEUNGGULAN SISTEM
    # ------------------------------------------------------------------
    m3 = SLIDES_META[3]
    th3 = THEMES[m3["theme"]]
    s4 = prs.slides.add_slide(blank)
    add_bg_and_chrome_pptx(s4, m3, prs)
    add_header_pptx(s4, m3)
    s4.notes_slide.notes_text_frame.text = m3["notes"]

    s4_cards = [
        ("Notifikasi Order Real-Time", "Laravel Reverb WebSocket + Web Push VAPID membunyikan alarm order baru di browser admin & mengirim update status instan ke pelanggan."),
        ("Pembayaran Khas Sekolah (Cash & QRIS)", "Pelanggan memilih metode CASH (validasi uang tunai & kembalian otomatis), WhatsApp, atau QRIS COD sesuai kebiasaan transaksi di sekolah."),
        ("Mendukung Pre-Order & Tanpa Potongan", "Sistem tidak mengunci stok fisik secara kaku sehingga cocok untuk barang Pre-Order dan produk titipan mitra, serta bebas komisi platform."),
        ("Keamanan Zero-Trust & Hemat Server", "Dilindungi Cloudflare Turnstile, Device Trust (pencabutan perangkat admin), CSP, serta berjalan stabil di VPS 1GB berkat SQLite WAL."),
    ]
    for idx, (ct, cb) in enumerate(s4_cards):
        add_accent_card_pptx(s4, Inches(0.65), Inches(1.52 + idx * 1.32), Inches(5.55), Inches(1.20), f"0{idx+1}", ct, cb, th3)

    # Right Table Comparison Card
    comp_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.45), Inches(1.52), Inches(6.23), Inches(5.20))
    comp_box.fill.solid()
    comp_box.fill.fore_color.rgb = C_BG_CARD
    comp_box.line.color.rgb = C_BORDER
    comp_hdr = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.45), Inches(1.52), Inches(6.23), Inches(0.38))
    comp_hdr.fill.solid()
    comp_hdr.fill.fore_color.rgb = RGBColor(15, 23, 42)
    comp_hdr.line.fill.background()
    p_ch = comp_hdr.text_frame.paragraphs[0]
    p_ch.text = "MATRIKS PERBANDINGAN KEUNGGULAN SISTEM"
    p_ch.font.name = "Segoe UI"
    p_ch.font.size = Pt(9.5)
    p_ch.font.bold = True
    p_ch.font.color.rgb = C_WHITE
    p_ch.alignment = PP_ALIGN.CENTER

    comp_items = [
        ("Notifikasi", "Chat manual tanpa push", "Reverb WS + Web Push VAPID"),
        ("Pembayaran", "Hitung kembalian manual", "Cash Nominal + QRIS COD + WA"),
        ("Pre-Order", "Rekap manual di grup WA", "Tab Pre-Order & Kitchen Summary"),
        ("Keamanan", "Tanpa audit/device guard", "Turnstile + Sanctum + Device Revoke"),
        ("Database", "Tersebar di HP/kertas", "SQLite WAL + Indeks + MMAP 256MB"),
        ("Laporan", "Hitung omzet manual", "Analitik Growth + Ekspor XLSX/PDF"),
    ]
    for i, (asp, old, new) in enumerate(comp_items):
        ry = Inches(2.02 + i * 0.76)
        row_c = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.62), ry, Inches(5.89), Inches(0.66))
        row_c.fill.solid()
        row_c.fill.fore_color.rgb = C_WHITE
        row_c.line.color.rgb = C_BORDER
        tb_r = s4.shapes.add_textbox(Inches(6.74), ry + Inches(0.06), Inches(5.65), Inches(0.54))
        tf_r = tb_r.text_frame
        tf_r.word_wrap = True
        pr1 = tf_r.paragraphs[0]
        pr1.text = f"{asp}:  [MitraXNine] {new}"
        pr1.font.name = "Segoe UI"
        pr1.font.size = Pt(9)
        pr1.font.bold = True
        pr1.font.color.rgb = th3["tx"]
        pr2 = tf_r.add_paragraph()
        pr2.text = f"Sistem Lama/Umum: {old}"
        pr2.font.name = "Segoe UI"
        pr2.font.size = Pt(8)
        pr2.font.color.rgb = C_MUTED

    # ------------------------------------------------------------------
    # SLIDE 5: TAHAPAN PENGERJAAN & SINTAK DATABASE
    # ------------------------------------------------------------------
    m4 = SLIDES_META[4]
    th4 = THEMES[m4["theme"]]
    s5 = prs.slides.add_slide(blank)
    add_bg_and_chrome_pptx(s5, m4, prs)
    add_header_pptx(s5, m4)
    s5.notes_slide.notes_text_frame.text = m4["notes"]

    phases = [
        ("Tahap 1: Analisis Kebutuhan", "Observasi operasional BC SMKN 9 & pemetaan Mind Map."),
        ("Tahap 2: Desain Database & API", "Rancangan 17 tabel relasional & kontrak endpoint REST."),
        ("Tahap 3: Backend Laravel 12", "Migrasi SQL, koneksi WAL, middleware & 15+ Controller."),
        ("Tahap 4: Frontend React 19", "Koneksi Axios/Echo, Zustand store & halaman UI responsif."),
        ("Tahap 5: Keamanan & Real-Time", "Turnstile, cartIntegrity hash, Web Push & optimasi WebP."),
        ("Tahap 6: Uji & Deploy Produksi", "Uji integritas PHPUnit & rilis ke VPS mitrax9.com."),
    ]
    for i, (pt, pd) in enumerate(phases):
        add_accent_card_pptx(s5, Inches(0.65), Inches(1.52 + i * 0.88), Inches(5.45), Inches(0.79), f"T{i+1}", pt, pd, th4)

    db_code = """-- 17 Tabel Inti via Laravel Migrations (SQLite WAL / MySQL)
CREATE TABLE users (
  id INTEGER PRIMARY KEY AUTOINCREMENT, name VARCHAR(255),
  email VARCHAR(255) UNIQUE, phone VARCHAR(20), role VARCHAR(32),
  is_banned TINYINT(1) DEFAULT 0, last_active_at DATETIME
);
CREATE TABLE products (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  partner_id INTEGER REFERENCES partners(id) ON DELETE SET NULL,
  category_id INTEGER NOT NULL REFERENCES categories(id),
  name VARCHAR(255), slug VARCHAR(255) UNIQUE, price DECIMAL(12,2),
  is_available TINYINT(1) DEFAULT 1, is_preorder TINYINT(1) DEFAULT 0,
  variant_groups TEXT NULL -- JSON kombinasi varian
);
CREATE INDEX idx_products_available_name ON products(is_available, name);

CREATE TABLE orders (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
  order_code VARCHAR(255) UNIQUE, payment_method VARCHAR(16),
  cash_nominal DECIMAL(12,2), change_amount DECIMAL(12,2),
  status VARCHAR(32) DEFAULT 'PENDING', total_amount DECIMAL(12,2)
);
CREATE TABLE order_items (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  order_id INTEGER REFERENCES orders(id) ON DELETE CASCADE,
  product_id INTEGER REFERENCES products(id), quantity INT, price_at_purchase DECIMAL(12,2)
);"""
    add_code_panel_pptx(s5, Inches(6.35), Inches(1.52), Inches(6.33), Inches(5.20), "Sintak Pembuatan Database (DDL SQL & Relasi FK)", db_code, th4)

    # ------------------------------------------------------------------
    # SLIDE 6: FILE KONEKSI & FUNGSI CONTROLLER BACKEND
    # ------------------------------------------------------------------
    m5 = SLIDES_META[5]
    th5 = THEMES[m5["theme"]]
    s6 = prs.slides.add_slide(blank)
    add_bg_and_chrome_pptx(s6, m5, prs)
    add_header_pptx(s6, m5)
    s6.notes_slide.notes_text_frame.text = m5["notes"]

    conn_code = """// 1) Backend: backend/config/database.php & AppServiceProvider.php
'sqlite' => [
  'driver' => 'sqlite',
  'database' => env('DB_DATABASE', database_path('database.sqlite')),
  'foreign_key_constraints' => true, 'busy_timeout' => 30000,
  'journal_mode' => 'WAL', 'synchronous' => 'NORMAL',
],
// AppServiceProvider::boot() -> PRAGMA cache_size=-20000; mmap_size=268435456;

// 2) Frontend: frontend/src/lib/api.js & echo.js
const api = axios.create({ baseURL: '/api' });
api.interceptors.request.use((config) => {
  // Sisipkan Bearer Token Sanctum + Header X-Device-Id
  if (state?.token) config.headers.Authorization = `Bearer ${state.token}`;
  Object.assign(config.headers, getDeviceHeaders());
  return config;
});
// cachedGet() -> SWR cache 60 detik; getEcho(token) -> Laravel Reverb WS"""
    add_code_panel_pptx(s6, Inches(0.65), Inches(1.52), Inches(6.15), Inches(5.20), "File Koneksi Backend (WAL) & Frontend (Axios + Echo)", conn_code, th5)

    be_cards = [
        ("AuthController.php", "login(), register(), logout(), me(), myOrders(), updatePassword(): Autentikasi Sanctum + validasi Turnstile, cek ban & pembatasan ubah sandi."),
        ("Pub/CatalogController.php", "products(), featured(), flashSale(), product(), recommended(): Katalog cache berversi, pencarian multi-token & harga event promo."),
        ("Pub/CheckoutController.php", "store(), applyCoupon(), trackOrder(), cancelOrderByCustomer(): DB::transaction() atomik order & item, hitung kembalian CASH & broadcast Reverb."),
        ("Admin Order, Product & Report", "OrderController (updateStatus, kitchenSummary, export), ProductController (storeOptimizedImage WebP), ReportController (analytics, XLSX/PDF)."),
    ]
    for idx, (ct, cb) in enumerate(be_cards):
        add_accent_card_pptx(s6, Inches(7.00), Inches(1.52 + idx * 1.32), Inches(5.68), Inches(1.20), f"F{idx+1}", ct, cb, th5)

    # ------------------------------------------------------------------
    # SLIDE 7: HALAMAN FRONTEND & FUNGSI SCRIPT
    # ------------------------------------------------------------------
    m6 = SLIDES_META[6]
    th6 = THEMES[m6["theme"]]
    s7 = prs.slides.add_slide(blank)
    add_bg_and_chrome_pptx(s7, m6, prs)
    add_header_pptx(s7, m6)
    s7.notes_slide.notes_text_frame.text = m6["notes"]

    fe_left = [
        ("App.jsx & Zustand Stores", "Guards: CustomerMaintenanceGuard, AdminGuard, SuperAdminGuard. Stores: authStore (login/logout), cartStore (addItem, selectedTotal)."),
        ("HomePage & CatalogPage", "loadFlashSale(), updateParams(), handleSearchSubmit(): Hitung mundur event promo, filter kategori/mitra & tab Utama/Mitra."),
        ("ProductPage & CartPage", "handleOptionSelect(), handleAddToCart(), handleToggleItem(): Pemilihan varian kombinasi & segel anti-tamper cartIntegrity."),
        ("CheckoutPage & OrderTrackingPage", "handleApplyCoupon(), handleSubmitOrder(), fetchTrackOrder(), handleDownloadReceipt(): Order CASH/WA/QRIS, lacak & live chat."),
    ]
    fe_right = [
        ("admin/DashboardPage.jsx", "fetchDashboardData(), handleCopyCode(): Menampilkan KPI omzet, persentase tumbuh, grafik 7 hari & 5 produk terlaris."),
        ("admin/OrdersPage & InvoicePage", "fetchOrders(), handleNewOrder(), handleStatusUpdate(), buildWaMessage(): Proses pesanan real-time, kitchen summary & cetak invoice."),
        ("admin/ProductFormPage & Events", "handleImageChange(), addVariantAttribute(), generateSeo(): Kompres gambar WebP di klien, generator varian & kelola event promo."),
        ("admin/Reports, Logs & UsersPage", "fetchAnalytics(), handleExportExcel(), handleRevokeDevice(), openBanModal(): Analitik bisnis, audit trail & kontrol akses."),
    ]
    for idx, (ct, cb) in enumerate(fe_left):
        add_accent_card_pptx(s7, Inches(0.65), Inches(1.52 + idx * 1.32), Inches(5.88), Inches(1.20), f"P{idx+1}", ct, cb, THEMES["sky"])
    for idx, (ct, cb) in enumerate(fe_right):
        add_accent_card_pptx(s7, Inches(6.80), Inches(1.52 + idx * 1.32), Inches(5.88), Inches(1.20), f"A{idx+1}", ct, cb, th6)

    # ------------------------------------------------------------------
    # SLIDE 8: KEAMANAN, PENGUJIAN & PENUTUP
    # ------------------------------------------------------------------
    m7 = SLIDES_META[7]
    th7 = THEMES[m7["theme"]]
    s8 = prs.slides.add_slide(blank)
    add_bg_and_chrome_pptx(s8, m7, prs)
    add_header_pptx(s8, m7)
    s8.notes_slide.notes_text_frame.text = m7["notes"]

    s8_cards = [
        ("Keamanan Input & Query", "Validasi request ketat di setiap controller, Eloquent ORM / PDO parameterized queries anti-SQLi, dan SecurityHeaders CSP + X-Frame-Options."),
        ("Proteksi Bot & Integritas Data", "Cloudflare Turnstile pada login/register/checkout, rate limiter API, serta segel kriptografis cartIntegrity mencegah manipulasi harga keranjang."),
        ("Kontrol Perangkat & Audit Trail", "Middleware check.device memblokir perangkat admin yang di-revoke oleh Super Admin, dan ActivityLogService merekam semua mutasi data."),
        ("Verifikasi & Produksi mitrax9.com", "Rangkaian uji fitur PHPUnit lulus dan sistem telah beroperasi aktif melayani pesanan Business Center SMK Negeri 9 Semarang."),
    ]
    for idx, (ct, cb) in enumerate(s8_cards):
        add_accent_card_pptx(s8, Inches(0.65), Inches(1.52 + idx * 1.32), Inches(6.25), Inches(1.20), f"0{idx+1}", ct, cb, th7)

    # Right Timing & Summary Panel
    sum_box = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.15), Inches(1.52), Inches(5.53), Inches(5.20))
    sum_box.fill.solid()
    sum_box.fill.fore_color.rgb = C_BG_CARD
    sum_box.line.color.rgb = C_BORDER
    sum_hdr = s8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.15), Inches(1.52), Inches(5.53), Inches(0.38))
    sum_hdr.fill.solid()
    sum_hdr.fill.fore_color.rgb = RGBColor(15, 23, 42)
    sum_hdr.line.fill.background()
    p_sh = sum_hdr.text_frame.paragraphs[0]
    p_sh.text = "ALOKASI PRESENTASI (8 SLIDE = 10 MENIT)"
    p_sh.font.name = "Segoe UI"
    p_sh.font.size = Pt(9.5)
    p_sh.font.bold = True
    p_sh.font.color.rgb = C_WHITE
    p_sh.alignment = PP_ALIGN.CENTER

    tb_tm = s8.shapes.add_textbox(Inches(7.35), Inches(2.05), Inches(5.13), Inches(3.2))
    tf_tm = tb_tm.text_frame
    tf_tm.word_wrap = True
    for i, sm in enumerate(SLIDES_META):
        p = tf_tm.paragraphs[0] if i == 0 else tf_tm.add_paragraph()
        p.text = f"• Slide {i+1} ({sm['dur']}) — {sm['title']}"
        p.font.name = "Segoe UI"
        p.font.size = Pt(9.2)
        p.font.color.rgb = C_TEXT
        p.space_after = Pt(5)

    close_card = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.35), Inches(5.30), Inches(5.13), Inches(1.22))
    close_card.fill.solid()
    close_card.fill.fore_color.rgb = th7["bg"]
    close_card.line.color.rgb = th7["bd"]
    tf_cl = close_card.text_frame
    tf_cl.word_wrap = True
    pc1 = tf_cl.paragraphs[0]
    pc1.text = "TERIMA KASIH — SESI TANYA JAWAB"
    pc1.font.name = "Segoe UI"
    pc1.font.size = Pt(12)
    pc1.font.bold = True
    pc1.font.color.rgb = th7["tx"]
    pc1.alignment = PP_ALIGN.CENTER
    pc2 = tf_cl.add_paragraph()
    pc2.text = "Rudie Sabilillah Azwan Murti  •  XII PPLG  •  SMK Negeri 9 Semarang\nDeliverables: PRD (.docx/.pdf), XMind (.xmind), PPTX (8 Slide) dalam .rar"
    pc2.font.name = "Segoe UI"
    pc2.font.size = Pt(8.5)
    pc2.font.color.rgb = C_TEXT
    pc2.alignment = PP_ALIGN.CENTER

    prs.save(PPTX_OUT)
    shutil.copy2(PPTX_OUT, os.path.join(KUMPUL_DIR, os.path.basename(PPTX_OUT)))
    print(f"[OK] PPTX (8 Slide / 10 Menit) berhasil dibuat: {PPTX_OUT}")


# ==============================================================================
# GENERATOR PRESENTASI PDF (8 HALAMAN LANDSCAPE A4)
# ==============================================================================
class PresCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._states = []

    def showPage(self):
        self._states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        for st in self._states:
            self.__dict__.update(st)
            self.saveState()
            self.setFillColor(colors.HexColor("#0284c7"))
            self.rect(0, 591, 841.89, 4.27, fill=1, stroke=0)
            self.setStrokeColor(colors.HexColor("#e2e8f0"))
            self.setLineWidth(0.75)
            self.line(34, 26, 807.89, 26)
            self.setFont("Helvetica", 7.5)
            self.setFillColor(colors.HexColor("#64748b"))
            self.drawString(34, 14, "PRD Projek PKL — MitraXNine (Business Center SMK Negeri 9 Semarang)")
            self.drawRightString(807.89, 14, f"Rudie Sabilillah Azwan Murti (XII PPLG) • Slide {self._pageNumber} / 8")
            self.restoreState()
            super().showPage()
        super().save()


def pdf_card(title, body, th, width=370):
    p1 = Paragraph(f"<font color='{th['pri'].hexval()}'><b>●</b></font> <b>{title}</b>", ParagraphStyle("PT", fontName="Helvetica-Bold", fontSize=9.2, leading=12, textColor=colors.HexColor("#0f172a")))
    p2 = Paragraph(body, ParagraphStyle("PB", fontName="Helvetica", fontSize=8.0, leading=11.0, textColor=colors.HexColor("#334155")))
    t = Table([[p1], [p2]], colWidths=[width])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f8fafc")),
        ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#cbd5e1")),
        ("LINEBEFORE", (0, 0), (0, -1), 3, th["pri"]),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ]))
    return t


def pdf_code_panel(title, code_str, th, width=380):
    hdr = Paragraph(f"<b>{title}</b>", ParagraphStyle("CH", fontName="Helvetica-Bold", fontSize=8.2, leading=10.5, textColor=colors.HexColor("#7dd3fc")))
    s_code = ParagraphStyle("PC", fontName="Courier", fontSize=7.2, leading=9.8, textColor=colors.HexColor("#e2e8f0"))
    body = Preformatted(code_str, s_code)
    tbl = Table([[hdr], [body]], colWidths=[width])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), colors.HexColor("#1e293b")),
        ("BACKGROUND", (0, 1), (0, 1), colors.HexColor("#0f172a")),
        ("BOX", (0, 0), (-1, -1), 1.0, th["pri"]),
        ("TOPPADDING", (0, 0), (0, 0), 5),
        ("BOTTOMPADDING", (0, 0), (0, 0), 5),
        ("TOPPADDING", (0, 1), (0, 1), 7),
        ("BOTTOMPADDING", (0, 1), (0, 1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ]))
    return tbl


def pdf_win(url, tag, img_path, caption, th, w=380, max_h=245):
    im = Image.open(img_path)
    ratio = min((w - 10) / im.width, max_h / im.height)
    fw, fh = im.width * ratio, im.height * ratio
    hdr = Table([[
        Paragraph(f"<font color='#ef4444'>●</font> <font color='#f59e0b'>●</font> <font color='#10b981'>●</font> &nbsp; <font color='#64748b' size='6.5'>{url}</font>", ParagraphStyle("U")),
        Paragraph(f"<font color='{th['tx'].hexval()}' size='6.5'><b>{tag}</b></font>", ParagraphStyle("T", alignment=2)),
    ]], colWidths=[w * 0.56, w * 0.44])
    hdr.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f1f5f9")),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
    ]))
    cap = Paragraph(f"<i>{caption}</i>", ParagraphStyle("C", fontName="Helvetica-Oblique", fontSize=7, leading=9, textColor=colors.HexColor("#64748b"), alignment=1))
    tbl = Table([[hdr], [RLImage(img_path, width=fw, height=fh)], [cap]], colWidths=[w])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f8fafc")),
        ("BOX", (0, 0), (-1, -1), 0.75, colors.HexColor("#cbd5e1")),
        ("ALIGN", (0, 1), (0, 1), "CENTER"),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return tbl


def pdf_slide_header(story, meta):
    th = PDF_TH[meta["theme"]]
    p_cat = Paragraph(f"<b>● {meta['category']}</b>", ParagraphStyle("SC", fontName="Helvetica-Bold", fontSize=7.5, textColor=th["tx"]))
    t_cat = Table([[p_cat]], colWidths=[280], rowHeights=[15])
    t_cat.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), th["bg"]), ("BOX", (0, 0), (-1, -1), 0.5, th["bd"]), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 6)]))
    p_num = Paragraph(f"<b>{meta['num']} ({meta['dur']})</b>", ParagraphStyle("SN", fontName="Helvetica-Bold", fontSize=7.5, alignment=1, textColor=colors.HexColor("#0f172a")))
    t_num = Table([[p_num]], colWidths=[95], rowHeights=[15])
    t_num.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f1f5f9")), ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    top = Table([[t_cat, t_num]], colWidths=[675, 95])
    top.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    story.append(top)
    story.append(Spacer(1, 2))
    story.append(Paragraph(meta["title"], ParagraphStyle("ST", fontName="Helvetica-Bold", fontSize=16.5, leading=20, textColor=colors.HexColor("#0f172a"))))
    story.append(Paragraph(meta["subtitle"].replace("\n", " "), ParagraphStyle("SS", fontName="Helvetica", fontSize=8.5, leading=11, textColor=colors.HexColor("#64748b"), spaceAfter=4)))
    line = Table([[""]], colWidths=[770], rowHeights=[1.2])
    line.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#e2e8f0"))]))
    story.append(line)
    story.append(Spacer(1, 6))


def generate_pdf_pres():
    doc = SimpleDocTemplate(
        PDF_OUT, pagesize=landscape(A4), leftMargin=34, rightMargin=34, topMargin=20, bottomMargin=34,
        title="Presentasi PRD Projek PKL - MitraXNine", author="Rudie Sabilillah Azwan Murti"
    )
    p_mm = os.path.join(DIAG_DIR, "01_mindmap_sistem_mitraxnine.png")
    p_fc = os.path.join(DIAG_DIR, "02_flowchart_pelanggan_mitraxnine.png")
    p_fa = os.path.join(DIAG_DIR, "03_flowchart_admin_mitraxnine.png")
    story = []

    # Slide 1
    pdf_slide_header(story, SLIDES_META[0])
    id_txt = "<br/>".join([
        "<b>Nama Siswa:</b> Rudie Sabilillah Azwan Murti",
        "<b>Rekan Tim:</b> Zidan Fathul Hakim",
        "<b>Kelas / Jurusan:</b> XII PPLG — SMK Negeri 9 Semarang",
        "<b>Lokasi PKL:</b> Business Center (BC) SMK Negeri 9 Semarang",
        "<b>Stack Utama:</b> Laravel 12, React 19, SQLite WAL, Reverb",
        "<b>Target Presentasi:</b> 8 Slide Terstruktur (10 Menit)",
    ])
    left1 = [
        pdf_card("Identitas Penyusun & Projek PKL", id_txt, PDF_TH["sky"], 365),
        Spacer(1, 8),
        pdf_card("Ringkasan Eksekutif", "Platform digitalisasi pemesanan Business Center SMKN 9 Semarang dengan katalog produk sekolah & mitra, Pre-Order, pembayaran Cash/WA/QRIS, notifikasi WebSocket & Web Push, serta kontrol keamanan Zero-Trust.", PDF_TH["emerald"], 365),
    ]
    t1 = Table([[left1, pdf_win("https://mitrax9.com", "● LIVE SYSTEM", p_mm, "Peta Konsep Sistem MitraXNine", PDF_TH["sky"], 385, 255)]], colWidths=[378, 392])
    t1.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
    story.append(t1)
    story.append(PageBreak())

    # Slide 2
    pdf_slide_header(story, SLIDES_META[1])
    c2 = [
        pdf_card("01 Masalah Manual BC", "Order chat WA & kertas rawan salah hitung kembalian dan tanpa pelacakan status.", PDF_TH["emerald"], 365), Spacer(1, 5),
        pdf_card("02 Aktor & Hak Akses", "Guest, Pelanggan Terdaftar, Admin BC, dan Super Admin dengan pemisahan guard.", PDF_TH["emerald"], 365), Spacer(1, 5),
        pdf_card("03 Storefront & Admin", "Katalog, varian JSON, kupon, checkout tunai/WA/QRIS, dashboard KPI & ekspor XLSX/PDF.", PDF_TH["emerald"], 365), Spacer(1, 5),
        pdf_card("04 Arsitektur & File XMind", "Tersedia file MindMap_Sistem_MitraXNine.xmind asli untuk dibuka di aplikasi XMind.", PDF_TH["emerald"], 365),
    ]
    t2 = Table([[c2, pdf_win("MindMap_Sistem_MitraXNine.xmind", "● 4 PILAR", p_mm, "Mind Map Sistem MitraXNine", PDF_TH["emerald"], 385, 255)]], colWidths=[378, 392])
    t2.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
    story.append(t2)
    story.append(PageBreak())

    # Slide 3
    pdf_slide_header(story, SLIDES_META[2])
    t3 = Table([[
        pdf_win("Alur Pelanggan (Storefront)", "● BUYER FLOW", p_fc, "Katalog -> Keranjang -> Checkout -> Track & Chat", PDF_TH["emerald"], 375, 255),
        pdf_win("Alur Admin & Super Admin", "● RBAC + DEVICE", p_fa, "Login -> Middleware -> Order, Katalog & Laporan", PDF_TH["violet"], 375, 255),
    ]], colWidths=[385, 385])
    t3.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
    story.append(t3)
    story.append(PageBreak())

    # Slide 4
    pdf_slide_header(story, SLIDES_META[3])
    c4_l = [
        pdf_card("01 Real-Time Reverb & Web Push", "Pesanan baru langsung berbunyi di browser Admin & update status terkirim instan.", PDF_TH["amber"], 370), Spacer(1, 5),
        pdf_card("02 Pembayaran Khas Sekolah", "CASH (validasi uang tunai & kembalian otomatis), WhatsApp, dan QRIS COD.", PDF_TH["amber"], 370), Spacer(1, 5),
        pdf_card("03 Pre-Order & Bebas Komisi", "Tanpa kunci stok kaku sehingga cocok untuk Pre-Order dan produk mitra BC.", PDF_TH["amber"], 370), Spacer(1, 5),
        pdf_card("04 Zero-Trust & SQLite WAL", "Turnstile, Device Revoke, Audit Log & ringan stabil di VPS 1GB RAM.", PDF_TH["amber"], 370),
    ]
    c4_r = [
        pdf_card("Perbandingan vs Sistem Manual", "Manual: rekap chat WA, rawan selisih kembalian, laporan manual.", PDF_TH["sky"], 370), Spacer(1, 6),
        pdf_card("Perbandingan vs POS Umum", "POS Umum: butuh gateway berbayar/komisi & kunci stok kaku tanpa fitur PO sekolah.", PDF_TH["sky"], 370), Spacer(1, 6),
        pdf_card("Nilai Tambah MitraXNine", "SPA React 19 + PWA + Laravel 12 API + SWR Cache + WebP Optimizer + Ekspor XLSX/PDF.", PDF_TH["emerald"], 370),
    ]
    t4 = Table([[c4_l, c4_r]], colWidths=[385, 385])
    t4.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
    story.append(t4)
    story.append(PageBreak())

    # Slide 5
    pdf_slide_header(story, SLIDES_META[4])
    c5_l = [
        pdf_card("Tahap 1-2: Analisis & Desain DB/API", "Pemetaan aktor BC SMKN 9, Mind Map, 17 tabel relasional & routing REST API.", PDF_TH["sky"], 365), Spacer(1, 5),
        pdf_card("Tahap 3-4: Backend & Frontend", "Laravel 12 (SQLite WAL, 15+ Controller) & React 19 (Zustand, Axios SWR, PWA).", PDF_TH["sky"], 365), Spacer(1, 5),
        pdf_card("Tahap 5-6: Keamanan & Deploy", "Turnstile, Reverb, Web Push, WebP 1080px, uji PHPUnit & deploy ke mitrax9.com.", PDF_TH["sky"], 365),
    ]
    sql_short = """CREATE TABLE products (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  partner_id INTEGER REFERENCES partners(id),
  category_id INTEGER NOT NULL REFERENCES categories(id),
  name VARCHAR(255), slug VARCHAR(255) UNIQUE,
  price DECIMAL(12,2), is_available TINYINT(1),
  is_preorder TINYINT(1), variant_groups TEXT
);
CREATE INDEX idx_products_available_name ON products(is_available, name);

CREATE TABLE orders (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER REFERENCES users(id),
  order_code VARCHAR(255) UNIQUE,
  payment_method VARCHAR(16), -- WA | CASH
  cash_nominal DECIMAL(12,2), change_amount DECIMAL(12,2),
  status VARCHAR(32) DEFAULT 'PENDING', total_amount DECIMAL(12,2)
);"""
    s_code = ParagraphStyle("PC", fontName="Courier", fontSize=6.8, leading=9.2, textColor=colors.HexColor("#e2e8f0"), backColor=colors.HexColor("#0f172a"), borderPadding=8)
    t5 = Table([[c5_l, pdf_code_panel("Sintak Pembuatan Database (DDL SQL & Relasi FK)", sql_short, PDF_TH["sky"], 390)]], colWidths=[378, 392])
    t5.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
    story.append(t5)
    story.append(PageBreak())

    # Slide 6
    pdf_slide_header(story, SLIDES_META[5])
    conn_short = """// backend/config/database.php + AppServiceProvider::boot()
'sqlite' => [
  'driver' => 'sqlite', 'journal_mode' => 'WAL',
  'busy_timeout' => 30000, 'synchronous' => 'NORMAL',
  'foreign_key_constraints' => true,
],
// PRAGMA cache_size = -20000; mmap_size = 268435456;

// frontend/src/lib/api.js & echo.js
api.interceptors.request.use((config) => {
  if (token) config.headers.Authorization = `Bearer ${token}`;
  Object.assign(config.headers, getDeviceHeaders());
  return config;
}); // + cachedGet() SWR 60s & getEcho(token) Reverb"""
    c6_r = [
        pdf_card("AuthController", "login(), register(), logout(), me(), myOrders(), updatePassword()", PDF_TH["emerald"], 370), Spacer(1, 5),
        pdf_card("Catalog & CheckoutController", "products(), flashSale(), store() DB::transaction, applyCoupon(), trackOrder()", PDF_TH["emerald"], 370), Spacer(1, 5),
        pdf_card("Admin Order & ProductController", "updateStatus(), kitchenSummary(), export(), storeOptimizedImage() WebP", PDF_TH["emerald"], 370), Spacer(1, 5),
        pdf_card("Report, Device & UserController", "analytics(), export(), revoke() device, toggleBan(), forceLogout()", PDF_TH["emerald"], 370),
    ]
    t6 = Table([[pdf_code_panel("File Koneksi Backend (WAL) & Frontend (Axios + Echo)", conn_short, PDF_TH["emerald"], 378), c6_r]], colWidths=[384, 386])
    t6.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
    story.append(t6)
    story.append(PageBreak())

    # Slide 7
    pdf_slide_header(story, SLIDES_META[6])
    c7_l = [
        pdf_card("App.jsx & Zustand Stores", "CustomerMaintenanceGuard, AdminGuard, SuperAdminGuard, authStore, cartStore.", PDF_TH["sky"], 370), Spacer(1, 5),
        pdf_card("CatalogPage & ProductPage", "loadFlashSale(), updateParams(), handleOptionSelect(), handleAddToCart().", PDF_TH["sky"], 370), Spacer(1, 5),
        pdf_card("CheckoutPage.jsx", "handleApplyCoupon(), handleSubmitOrder(), validasi Turnstile & cash_nominal.", PDF_TH["sky"], 370), Spacer(1, 5),
        pdf_card("OrderTracking & CustomerChat", "fetchTrackOrder(), handleCancelOrder(), handleDownloadReceipt(), handleSend().", PDF_TH["sky"], 370),
    ]
    c7_r = [
        pdf_card("admin/DashboardPage.jsx", "fetchDashboardData(), KPI omzet hari ini, grafik mingguan & top 5 produk.", PDF_TH["violet"], 370), Spacer(1, 5),
        pdf_card("admin/OrdersPage & InvoicePage", "handleNewOrder(), handleStatusUpdate(), buildWaMessage(), KitchenSummary.", PDF_TH["violet"], 370), Spacer(1, 5),
        pdf_card("admin/ProductFormPage & Events", "handleImageChange(), addVariantAttribute(), generateSeo(), kelola promo.", PDF_TH["violet"], 370), Spacer(1, 5),
        pdf_card("admin/Reports, Logs & UsersPage", "fetchAnalytics(), handleExportExcel(), handleRevokeDevice(), openBanModal().", PDF_TH["violet"], 370),
    ]
    t7 = Table([[c7_l, c7_r]], colWidths=[385, 385])
    t7.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
    story.append(t7)
    story.append(PageBreak())

    # Slide 8
    pdf_slide_header(story, SLIDES_META[7])
    c8_l = [
        pdf_card("01 Keamanan Input & SQLi", "Validasi Laravel Request, Eloquent/PDO parameterized query & SecurityHeaders CSP.", PDF_TH["sky"], 370), Spacer(1, 5),
        pdf_card("02 Anti-Bot & Integritas", "Cloudflare Turnstile, rate limit API & hash anti-tamper cartIntegrity.", PDF_TH["sky"], 370), Spacer(1, 5),
        pdf_card("03 Audit Log & Device Guard", "ActivityLogService & AdminDevice pencabutan perangkat instan oleh Super Admin.", PDF_TH["sky"], 370), Spacer(1, 5),
        pdf_card("04 Siap Operasional Produksi", "Teruji PHPUnit & aktif beroperasi di https://mitrax9.com untuk BC SMKN 9.", PDF_TH["emerald"], 370),
    ]
    timing_lines = "<br/>".join([f"<b>Slide {i+1} ({m['dur']}):</b> {m['title']}" for i, m in enumerate(SLIDES_META)])
    c8_r = [
        pdf_card("Alokasi Waktu Presentasi (Total 10 Menit)", timing_lines, PDF_TH["violet"], 370), Spacer(1, 8),
        pdf_card("Terima Kasih — Sesi Tanya Jawab", "Rudie Sabilillah Azwan Murti (XII PPLG SMKN 9 Semarang)<br/>Seluruh dokumen (.docx, .pdf, .pptx, .xmind) terpaket dalam arsip .rar.", PDF_TH["emerald"], 370),
    ]
    t8 = Table([[c8_l, c8_r]], colWidths=[385, 385])
    t8.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
    story.append(t8)

    doc.build(story, canvasmaker=PresCanvas)
    shutil.copy2(PDF_OUT, os.path.join(KUMPUL_DIR, os.path.basename(PDF_OUT)))
    print(f"[OK] PDF Presentasi (8 Slide) berhasil dibuat: {PDF_OUT}")


if __name__ == "__main__":
    generate_pptx()
    generate_pdf_pres()
