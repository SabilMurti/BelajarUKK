#!/usr/bin/env python3
"""
Generator Mind Map (.xmind + PNG) dan Flowchart Sistem MitraXNine (PNG)
Untuk dokumen PRD Projek PKL Kelas XII PPLG SMK Negeri 9 Semarang.
"""
import json
import math
import os
import uuid
import zipfile
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOK_DIR = os.path.join(BASE_DIR, "dokumen")
DIAG_DIR = os.path.join(DOK_DIR, "diagrams")
KUMPUL_DIR = os.path.join(BASE_DIR, "Yang Dikumpulin")

os.makedirs(DIAG_DIR, exist_ok=True)
os.makedirs(KUMPUL_DIR, exist_ok=True)

FONT_REG = "/usr/share/fonts/TTF/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"
FONT_ITALIC = "/usr/share/fonts/TTF/DejaVuSans-Oblique.ttf"
FONT_MONO = "/usr/share/fonts/TTF/JetBrainsMono-Regular.ttf"


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, font, max_width):
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        test = f"{cur} {w}".strip()
        bbox = draw.textbbox((0, 0), test, font=font)
        if bbox[2] - bbox[0] <= max_width or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_round_box(draw, xy, radius, fill, outline, width=2, shadow=True):
    x1, y1, x2, y2 = xy
    if shadow:
        draw.rounded_rectangle(
            (x1 + 4, y1 + 5, x2 + 4, y2 + 5),
            radius=radius,
            fill=(226, 232, 240),
        )
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def draw_arrow(draw, pts, color=(71, 85, 105), width=3, head_size=10):
    for i in range(len(pts) - 1):
        draw.line([pts[i], pts[i + 1]], fill=color, width=width)
    x1, y1 = pts[-2]
    x2, y2 = pts[-1]
    angle = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head_size * math.cos(angle - math.pi / 6), y2 - head_size * math.sin(angle - math.pi / 6))
    p2 = (x2 - head_size * math.cos(angle + math.pi / 6), y2 - head_size * math.sin(angle + math.pi / 6))
    draw.polygon([(x2, y2), p1, p2], fill=color)


def draw_diamond(draw, cx, cy, hw, hh, fill, outline, width=2):
    pts_shadow = [(cx + 4, cy - hh + 5), (cx + hw + 4, cy + 5), (cx + 4, cy + hh + 5), (cx - hw + 4, cy + 5)]
    draw.polygon(pts_shadow, fill=(226, 232, 240))
    pts = [(cx, cy - hh), (cx + hw, cy), (cx, cy + hh), (cx - hw, cy)]
    draw.polygon(pts, fill=fill, outline=outline, width=width)


def draw_centered_lines(draw, cx, cy, lines, font, color, line_gap=4):
    heights = []
    widths = []
    for ln in lines:
        b = draw.textbbox((0, 0), ln, font=font)
        widths.append(b[2] - b[0])
        heights.append(b[3] - b[1])
    total_h = sum(heights) + line_gap * max(0, len(lines) - 1)
    y = cy - total_h / 2
    for ln, h, w in zip(lines, heights, widths):
        draw.text((cx - w / 2, y), ln, font=font, fill=color)
        y += h + line_gap


def draw_bezier_branch(draw, p0, p1, color, width=4):
    cx = (p0[0] + p1[0]) / 2
    pts = []
    steps = 32
    for i in range(steps + 1):
        t = i / steps
        u = 1 - t
        # Cubic Bezier with horizontal control points
        x = (u**3) * p0[0] + 3 * (u**2) * t * cx + 3 * u * (t**2) * cx + (t**3) * p1[0]
        y = (u**3) * p0[1] + 3 * (u**2) * t * p0[1] + 3 * u * (t**2) * p1[1] + (t**3) * p1[1]
        pts.append((x, y))
    draw.line(pts, fill=color, width=width, joint="curve")


# ==============================================================================
# 1. GENERATE FILE XMIND ASLI (MindMap_Sistem_MitraXNine.xmind)
# ==============================================================================
MINDMAP_SPEC = {
    "title": "Sistem MitraXNine\n(E-Commerce & Order BC SMKN 9 Semarang)",
    "branches": [
        {
            "title": "1. Aktor & Hak Akses",
            "color": (2, 132, 199),
            "light": (224, 242, 254),
            "border": (125, 211, 252),
            "side": "left",
            "items": [
                ("Pelanggan / Guest", "Lihat katalog, keranjang, checkout, lacak order & live chat"),
                ("Pelanggan Terdaftar", "Auth Sanctum, riwayat order pribadi & tier belanja"),
                ("Admin BC", "CRUD produk, kategori, kupon, event, kelola pesanan & chat"),
                ("Super Admin", "Kelola user/ban, mitra, device trust, audit log & pengaturan"),
            ],
        },
        {
            "title": "2. Modul Pelanggan (Storefront)",
            "color": (5, 150, 105),
            "light": (209, 250, 229),
            "border": (110, 231, 183),
            "side": "left",
            "items": [
                ("Katalog & Rekomendasi", "Filter kategori/mitra/tab, pencarian multi-token & flash sale"),
                ("Varian & Pre-Order", "Varian kombinasi JSON, status PO, wishlist & harga promo"),
                ("Keranjang & Kupon", "Zustand store, segel anti-tamper & diskon kupon"),
                ("Checkout Multi-Metode", "Tunai (hitung kembalian), WhatsApp, QRIS COD + Turnstile"),
                ("Lacak Order & Live Chat", "Tracking kode ORD-..., cetak struk PDF & chat real-time"),
            ],
        },
        {
            "title": "3. Modul Admin & Operasional",
            "color": (124, 58, 237),
            "light": (237, 233, 254),
            "border": (196, 181, 253),
            "side": "right",
            "items": [
                ("Dashboard KPI Real-Time", "Omzet hari ini, persentase tumbuh, grafik 7 hari & top produk"),
                ("Manajemen Order & Dapur", "Update PENDING -> PAID -> COMPLETED, kitchen summary & bulk"),
                ("Katalog, Event & Mitra", "Form produk multi-foto WebP, event promo & mitra sekolah"),
                ("Laporan & Ekspor Data", "Analitik periodik, rekap pembayaran, ekspor XLSX & PDF"),
                ("Audit Log & Device Trust", "Rekam jejak aksi admin serta registrasi/revoke perangkat"),
            ],
        },
        {
            "title": "4. Arsitektur & Keamanan",
            "color": (217, 119, 6),
            "light": (254, 243, 199),
            "border": (252, 211, 77),
            "side": "right",
            "items": [
                ("Frontend React 19 SPA/PWA", "Vite, Tailwind v4, Zustand, Axios SWR Cache & Web Push"),
                ("Backend Laravel 12 API", "Controller Pub/Admin/SuperAdmin, Sanctum & RoleMiddleware"),
                ("SQLite WAL Optimized", "PRAGMA WAL, busy_timeout 30s, mmap 256MB & indeks query"),
                ("Real-Time Reverb & SSE", "Laravel Reverb WebSocket, Echo & Server-Sent Events"),
                ("Zero-Trust Security", "Cloudflare Turnstile, CSP Headers, Rate Limit & Validasi"),
            ],
        },
    ],
}


def make_topic(title, children=None):
    node = {"id": uuid.uuid4().hex, "class": "topic", "title": title}
    if children:
        node["children"] = {"attached": children}
    return node


def build_xmind_file(out_path, thumb_path):
    attached_branches = []
    for br in MINDMAP_SPEC["branches"]:
        sub_nodes = []
        for item_title, item_desc in br["items"]:
            sub_nodes.append(make_topic(item_title, [make_topic(item_desc)]))
        attached_branches.append(make_topic(br["title"], sub_nodes))

    root_topic = {
        "id": uuid.uuid4().hex,
        "class": "topic",
        "title": MINDMAP_SPEC["title"].replace("\n", " "),
        "structureClass": "org.xmind.ui.map.clockwise",
        "children": {"attached": attached_branches},
    }
    content_json = [
        {
            "id": uuid.uuid4().hex,
            "revisionId": uuid.uuid4().hex,
            "class": "sheet",
            "title": "Konsep Sistem MitraXNine",
            "rootTopic": root_topic,
        }
    ]
    metadata_json = {"dataStructureVersion": "2", "layoutEngineVersion": "5"}
    manifest_json = {
        "file-entries": {
            "content.json": {},
            "metadata.json": {},
            "Thumbnails/thumbnail.png": {},
        }
    }

    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("content.json", json.dumps(content_json, ensure_ascii=False, indent=2))
        zf.writestr("metadata.json", json.dumps(metadata_json))
        zf.writestr("manifest.json", json.dumps(manifest_json))
        if os.path.exists(thumb_path):
            zf.write(thumb_path, "Thumbnails/thumbnail.png")
    print(f"[OK] File XMind dibuat: {out_path}")


# ==============================================================================
# 2. RENDER DIAGRAM MIND MAP PNG (2000 x 1160)
# ==============================================================================
def render_mindmap_png(out_path):
    W, H = 2000, 1160
    img = Image.new("RGB", (W, H), (248, 250, 252))
    draw = ImageDraw.Draw(img)

    # Subtle dot grid
    for gx in range(40, W, 40):
        for gy in range(110, H - 30, 40):
            draw.ellipse((gx - 1, gy - 1, gx + 1, gy + 1), fill=(226, 232, 240))

    # Top title banner
    draw.rectangle((0, 0, W, 92), fill=(15, 23, 42))
    draw.rectangle((0, 92, W, 98), fill=(2, 132, 199))
    draw.text((48, 20), "MIND MAP KONSEP SISTEM PROJEK PKL — MITRAXNINE (mitrax9.com)", font=fnt(FONT_BOLD, 28), fill=(255, 255, 255))
    draw.text((48, 56), "E-Commerce & Manajemen Order Business Center SMK Negeri 9 Semarang  |  Laravel 12 + React 19 + SQLite WAL + Reverb", font=fnt(FONT_REG, 16), fill=(148, 163, 184))

    # Center Root Node
    cx, cy = W // 2, 600
    rw, rh = 310, 130
    root_box = (cx - rw // 2, cy - rh // 2, cx + rw // 2, cy + rh // 2)
    draw_round_box(draw, root_box, radius=22, fill=(15, 23, 42), outline=(2, 132, 199), width=4)
    draw_centered_lines(
        draw, cx, cy,
        ["SISTEM MITRAXNINE", "Marketplace & Order BC", "SMK Negeri 9 Semarang"],
        fnt(FONT_BOLD, 20), (255, 255, 255), line_gap=6
    )

    # Branch placements: 2 left, 2 right
    branch_coords = [
        (560, 275),   # branch 0: left-top
        (560, 845),   # branch 1: left-bottom
        (1440, 275),  # branch 2: right-top
        (1440, 845),  # branch 3: right-bottom
    ]

    f_br = fnt(FONT_BOLD, 16)
    f_it = fnt(FONT_BOLD, 14)
    f_ds = fnt(FONT_REG, 12)

    for b_idx, br in enumerate(MINDMAP_SPEC["branches"]):
        bx, by = branch_coords[b_idx]
        side = br["side"]
        col = br["color"]
        light = br["light"]
        border = br["border"]

        # Branch header box
        bw, bh = 325, 58
        b_box = (bx - bw // 2, by - bh // 2, bx + bw // 2, by + bh // 2)
        p_root = (cx - rw // 2 if side == "left" else cx + rw // 2, cy)
        p_br = (bx + bw // 2 if side == "left" else bx - bw // 2, by)
        draw_bezier_branch(draw, p_root, p_br, col, width=5)

        draw_round_box(draw, b_box, radius=14, fill=col, outline=col, width=2)
        draw_centered_lines(draw, bx, by, [br["title"]], f_br, (255, 255, 255))

        # Child leaf cards
        items = br["items"]
        n = len(items)
        card_w = 340
        card_h = 74
        gap_y = 14
        total_h = n * card_h + (n - 1) * gap_y
        start_y = by - total_h / 2 + card_h / 2
        if b_idx in (0, 2):
            start_y = max(165, start_y)
        else:
            start_y = min(H - 65 - total_h + card_h / 2, start_y)

        for i_idx, (it_title, it_desc) in enumerate(items):
            ly = int(start_y + i_idx * (card_h + gap_y))
            if side == "left":
                lx2 = bx - bw // 2 - 42
                lx1 = lx2 - card_w
                p_from = (bx - bw // 2, by)
                p_to = (lx2, ly)
            else:
                lx1 = bx + bw // 2 + 42
                lx2 = lx1 + card_w
                p_from = (bx + bw // 2, by)
                p_to = (lx1, ly)

            draw_bezier_branch(draw, p_from, p_to, border, width=3)
            draw_round_box(draw, (lx1, ly - card_h // 2, lx2, ly + card_h // 2), radius=10, fill=(255, 255, 255), outline=border, width=2)
            # Left color pill bar
            draw.rounded_rectangle((lx1, ly - card_h // 2, lx1 + 8, ly + card_h // 2), radius=4, fill=col)
            draw.text((lx1 + 18, ly - card_h // 2 + 10), it_title, font=f_it, fill=(15, 23, 42))
            desc_lines = wrap_text(draw, it_desc, f_ds, card_w - 30)
            ty = ly - card_h // 2 + 32
            for dl in desc_lines[:2]:
                draw.text((lx1 + 18, ty), dl, font=f_ds, fill=(71, 85, 105))
                ty += 16

    img.save(out_path, "PNG", optimize=True)
    print(f"[OK] Mind Map PNG dibuat: {out_path}")


# ==============================================================================
# 3. RENDER FLOWCHART ALUR PELANGGAN (1800 x 1180)
# ==============================================================================
def render_flowchart_customer(out_path):
    W, H = 1800, 1180
    img = Image.new("RGB", (W, H), (248, 250, 252))
    draw = ImageDraw.Draw(img)

    # Header
    draw.rectangle((0, 0, W, 92), fill=(15, 23, 42))
    draw.rectangle((0, 92, W, 98), fill=(5, 150, 105))
    draw.text((48, 20), "FLOWCHART ALUR PENGGUNA (PELANGGAN) — MITRAXNINE", font=fnt(FONT_BOLD, 27), fill=(255, 255, 255))
    draw.text((48, 56), "Alur Navigasi Katalog, Keranjang, Validasi Checkout, Pembayaran (Cash/WA/QRIS), hingga Pelacakan & Live Chat", font=fnt(FONT_REG, 15), fill=(148, 163, 184))

    f_t = fnt(FONT_BOLD, 16)
    f_s = fnt(FONT_REG, 13)
    f_lbl = fnt(FONT_BOLD, 13)

    # Column 1 (x=285), Column 2 (x=1015), Column 3 (x=1580)
    # 1. Start (col 1, y=170)
    draw_round_box(draw, (115, 135, 455, 205), radius=35, fill=(5, 150, 105), outline=(4, 120, 87), width=2)
    draw_centered_lines(draw, 285, 170, ["MULAI", "Akses Web https://mitrax9.com"], f_t, (255, 255, 255))

    # 2. Decision Maintenance (col 1, y=325)
    draw_arrow(draw, [(285, 205), (285, 250)])
    draw_diamond(draw, 285, 325, 155, 75, fill=(254, 243, 199), outline=(217, 119, 6), width=3)
    draw_centered_lines(draw, 285, 325, ["Mode Maintenance", "Aktif & Non-Admin?"], f_lbl, (146, 64, 14))

    # Branch Ya -> MaintenancePage (compact at 490..690, clear of corridor x=712..736)
    draw_arrow(draw, [(440, 325), (490, 325)])
    draw.text((448, 302), "YA", font=f_lbl, fill=(220, 38, 38))
    draw_round_box(draw, (490, 285, 692, 365), radius=12, fill=(254, 226, 226), outline=(220, 38, 38), width=2)
    draw_centered_lines(draw, 591, 325, ["MaintenancePage.jsx", "Tampil Halaman Pemeliharaan"], f_s, (153, 27, 27))

    # Branch Tidak -> Katalog (col 1, y=495)
    draw_arrow(draw, [(285, 400), (285, 445)])
    draw.text((297, 412), "TIDAK", font=f_lbl, fill=(5, 150, 105))
    draw_round_box(draw, (90, 445, 480, 545), radius=14, fill=(255, 255, 255), outline=(2, 132, 199), width=3)
    draw_centered_lines(draw, 285, 495, ["1. Katalog & Rekomendasi (CatalogPage)", "Filter kategori/mitra, search & event promo", "GET /api/catalog/products"], f_s, (15, 23, 42))

    # 3. Detail & Varian (col 1, y=645)
    draw_arrow(draw, [(285, 545), (285, 595)])
    draw_round_box(draw, (90, 595, 480, 695), radius=14, fill=(255, 255, 255), outline=(2, 132, 199), width=3)
    draw_centered_lines(draw, 285, 645, ["2. Detail Produk & Varian (ProductPage)", "Pilih kombinasi varian & cek status PO", "handleAddToCart() -> useCartStore"], f_s, (15, 23, 42))

    # 4. Cart & Kupon (col 1, y=800)
    draw_arrow(draw, [(285, 695), (285, 745)])
    draw_round_box(draw, (90, 745, 480, 855), radius=14, fill=(255, 255, 255), outline=(2, 132, 199), width=3)
    draw_centered_lines(draw, 285, 800, ["3. Keranjang Belanja (CartPage)", "Centang item, atur qty, segel cartIntegrity", "Lanjut ke halaman CheckoutPage"], f_s, (15, 23, 42))

    # Clean corridor at x=712 from Col 1 bottom to Col 2 top (x=1045, y=170)
    draw_arrow(draw, [(285, 855), (285, 955), (712, 955), (712, 172), (835, 172)])

    # Col 2: 4. Form Checkout & Kupon (x=1045, y=190)
    draw_round_box(draw, (835, 135, 1255, 245), radius=14, fill=(255, 255, 255), outline=(124, 58, 237), width=3)
    draw_centered_lines(draw, 1045, 190, ["4. Form Checkout & Kupon (CheckoutPage)", "Isi nama, no WA, ruang/alamat & catatan", "POST /api/checkout/apply-coupon + Turnstile"], f_s, (15, 23, 42))

    # Decision Metode Pembayaran (col 2, y=360)
    draw_arrow(draw, [(1045, 245), (1045, 285)])
    draw_diamond(draw, 1045, 360, 165, 75, fill=(237, 233, 254), outline=(124, 58, 237), width=3)
    draw_centered_lines(draw, 1045, 360, ["Pilih Metode", "Pembayaran?"], f_lbl, (91, 33, 182))

    # Branch CASH (x=765..1025) & WA/QRIS (x=1065..1325) - clear of x=712..740 corridor!
    draw_arrow(draw, [(880, 360), (855, 360), (855, 480)])
    draw.text((802, 410), "CASH", font=f_lbl, fill=(5, 150, 105))
    draw_round_box(draw, (760, 480, 1025, 580), radius=12, fill=(236, 253, 245), outline=(5, 150, 105), width=2)
    draw_centered_lines(draw, 892, 530, ["Pembayaran Tunai (CASH)", "Wajib input cash_nominal >= total", "Hitung kembalian otomatis"], f_s, (6, 95, 70))

    draw_arrow(draw, [(1210, 360), (1235, 360), (1235, 480)])
    draw.text((1245, 410), "WA / QRIS", font=f_lbl, fill=(2, 132, 199))
    draw_round_box(draw, (1065, 480, 1330, 580), radius=12, fill=(224, 242, 254), outline=(2, 132, 199), width=2)
    draw_centered_lines(draw, 1197, 530, ["WhatsApp / QRIS COD", "Wajib alamat pengantaran", "Siapkan link WA / QRIS Card"], f_s, (7, 89, 133))

    # Merge into DB Transaction (x=1045, y=705)
    draw_arrow(draw, [(892, 580), (892, 622), (1045, 622), (1045, 645)])
    draw_arrow(draw, [(1197, 580), (1197, 622), (1045, 622), (1045, 645)])
    draw_round_box(draw, (815, 645, 1275, 765), radius=14, fill=(239, 246, 255), outline=(37, 99, 235), width=3)
    draw_centered_lines(draw, 1045, 705, ["5. Proses Transaksi Atomik Backend", "POST /api/checkout -> CheckoutController::store()", "DB::transaction(): hitung harga event/varian/kupon", "Insert orders & order_items -> Generate ORD-..."], f_s, (30, 58, 138))

    # Decision valid?
    draw_arrow(draw, [(1045, 765), (1045, 810)])
    draw_diamond(draw, 1045, 875, 160, 65, fill=(254, 243, 199), outline=(217, 119, 6), width=3)
    draw_centered_lines(draw, 1045, 875, ["Validasi & Transaksi", "Berhasil (201)?"], f_lbl, (146, 64, 14))

    # Gagal -> route cleanly along x=734 (right next to x=712, zero box overlaps!)
    draw_arrow(draw, [(885, 875), (734, 875), (734, 212), (835, 212)])
    draw.text((742, 850), "TIDAK (Error Toast)", font=f_lbl, fill=(220, 38, 38))

    # Sukses -> Col 3
    draw_arrow(draw, [(1205, 875), (1375, 875), (1375, 210), (1410, 210)])
    draw.text((1225, 850), "YA (Sukses)", font=f_lbl, fill=(5, 150, 105))

    # Col 3 (x=1580)
    draw_round_box(draw, (1410, 150, 1750, 270), radius=14, fill=(255, 255, 255), outline=(5, 150, 105), width=3)
    draw_centered_lines(draw, 1580, 210, ["6. Notifikasi Real-Time", "Event NewOrderCreated", "Broadcast ke Reverb WS Admin", "& Web Push Notification"], f_s, (15, 23, 42))

    draw_arrow(draw, [(1580, 270), (1580, 330)])
    draw_round_box(draw, (1410, 330, 1750, 460), radius=14, fill=(255, 255, 255), outline=(2, 132, 199), width=3)
    draw_centered_lines(draw, 1580, 395, ["7. Lacak Status & Struk", "OrderTrackingPage (/pesanan/:code)", "Status: PENDING -> PAID ->", "COMPLETED | Unduh Struk PDF"], f_s, (15, 23, 42))

    draw_arrow(draw, [(1580, 460), (1580, 520)])
    draw_round_box(draw, (1410, 520, 1750, 640), radius=14, fill=(255, 255, 255), outline=(124, 58, 237), width=3)
    draw_centered_lines(draw, 1580, 580, ["8. Live Chat / Batalkan Order", "CustomerChatPage via Echo", "atau cancelOrderByCustomer()", "jika masih PENDING"], f_s, (15, 23, 42))

    draw_arrow(draw, [(1580, 640), (1580, 710)])
    draw_round_box(draw, (1440, 710, 1720, 785), radius=35, fill=(15, 23, 42), outline=(5, 150, 105), width=3)
    draw_centered_lines(draw, 1580, 747, ["SELESAI", "Pesanan Diterima Pelanggan"], f_t, (255, 255, 255))

    # Legend box bottom right
    draw_round_box(draw, (1390, 845, 1750, 1110), radius=12, fill=(255, 255, 255), outline=(203, 213, 225), width=2)
    draw.text((1415, 865), "LEGENDA SIMBOL FLOWCHART", font=fnt(FONT_BOLD, 14), fill=(15, 23, 42))
    draw.rounded_rectangle((1415, 902, 1485, 932), radius=15, fill=(5, 150, 105))
    draw.text((1500, 908), "Terminator (Mulai / Selesai)", font=f_s, fill=(51, 65, 85))
    draw.rounded_rectangle((1415, 952, 1485, 982), radius=6, fill=(255, 255, 255), outline=(2, 132, 199), width=2)
    draw.text((1500, 958), "Proses / Halaman / API Call", font=f_s, fill=(51, 65, 85))
    draw.polygon([(1450, 998), (1485, 1018), (1450, 1038), (1415, 1018)], fill=(254, 243, 199), outline=(217, 119, 6), width=2)
    draw.text((1500, 1010), "Keputusan / Validasi Kondisi", font=f_s, fill=(51, 65, 85))
    draw.rounded_rectangle((1415, 1055, 1485, 1085), radius=6, fill=(239, 246, 255), outline=(37, 99, 235), width=2)
    draw.text((1500, 1061), "Transaksi Database Atomik", font=f_s, fill=(51, 65, 85))

    img.save(out_path, "PNG", optimize=True)
    print(f"[OK] Flowchart Pelanggan dibuat: {out_path}")


# ==============================================================================
# 4. RENDER FLOWCHART ALUR ADMIN & SUPERADMIN (1800 x 1060)
# ==============================================================================
def render_flowchart_admin(out_path):
    W, H = 1800, 1060
    img = Image.new("RGB", (W, H), (248, 250, 252))
    draw = ImageDraw.Draw(img)

    draw.rectangle((0, 0, W, 92), fill=(15, 23, 42))
    draw.rectangle((0, 92, W, 98), fill=(124, 58, 237))
    draw.text((48, 20), "FLOWCHART ALUR ADMIN & SUPER ADMIN — MITRAXNINE", font=fnt(FONT_BOLD, 27), fill=(255, 255, 255))
    draw.text((48, 56), "Alur Autentikasi Sanctum, Device Guard, Manajemen Pesanan, Katalog WebP, Analitik & Kontrol Super Admin", font=fnt(FONT_REG, 15), fill=(148, 163, 184))

    f_t = fnt(FONT_BOLD, 16)
    f_s = fnt(FONT_REG, 13)
    f_lbl = fnt(FONT_BOLD, 13)

    # Top row: Login -> Auth API -> Device/Role Check -> Dashboard
    draw_round_box(draw, (70, 150, 320, 225), radius=35, fill=(124, 58, 237), outline=(109, 40, 217), width=2)
    draw_centered_lines(draw, 195, 187, ["MULAI (ADMIN)", "Buka /login"], f_t, (255, 255, 255))

    draw_arrow(draw, [(320, 187), (390, 187)])
    draw_round_box(draw, (390, 135, 760, 240), radius=14, fill=(255, 255, 255), outline=(124, 58, 237), width=3)
    draw_centered_lines(draw, 575, 187, ["1. Auth & Turnstile (LoginPage)", "POST /api/auth/login (rate limit 10/mnt)", "Hash::check + Cek Ban -> Token Sanctum"], f_s, (15, 23, 42))

    draw_arrow(draw, [(760, 187), (835, 187)])
    draw_diamond(draw, 1005, 187, 170, 72, fill=(254, 243, 199), outline=(217, 119, 6), width=3)
    draw_centered_lines(draw, 1005, 187, ["Middleware Lolos?", "role & check.device"], f_lbl, (146, 64, 14))

    # Revoked branch (up/down small)
    draw_arrow(draw, [(1005, 259), (1005, 315)])
    draw.text((1015, 272), "DITOLAK / REVOKED", font=f_lbl, fill=(220, 38, 38))
    draw_round_box(draw, (845, 315, 1165, 385), radius=12, fill=(254, 226, 226), outline=(220, 38, 38), width=2)
    draw_centered_lines(draw, 1005, 350, ["HTTP 403 Forbidden", "Perangkat dicabut / bukan Admin"], f_s, (153, 27, 27))

    # Lolos -> Dashboard
    draw_arrow(draw, [(1175, 187), (1270, 187)])
    draw.text((1190, 162), "LOLOS", font=f_lbl, fill=(5, 150, 105))
    draw_round_box(draw, (1270, 135, 1720, 240), radius=14, fill=(237, 233, 254), outline=(124, 58, 237), width=3)
    draw_centered_lines(draw, 1495, 187, ["2. Dashboard & Listener Real-Time", "DashboardPage: KPI Omzet, Grafik 7 Hari, Top 5", "Echo Reverb (NewOrderCreated) + Web Push VAPID"], f_s, (15, 23, 42))

    # Hub line at y=435 distributing to 4 Admin Modules
    draw_arrow(draw, [(1495, 240), (1495, 435), (245, 435), (245, 485)])
    draw_arrow(draw, [(1495, 435), (675, 435), (675, 485)])
    draw_arrow(draw, [(1495, 435), (1115, 435), (1115, 485)])
    draw_arrow(draw, [(1495, 435), (1545, 435), (1545, 485)])

    modules = [
        (
            245, (2, 132, 199), (224, 242, 254),
            "Modul A: Kelola Pesanan",
            [
                "• OrdersPage & Kitchen Summary",
                "• Cek nominal tunai & QRIS COD",
                "• PUT /orders/{id}/status (Flow)",
                "• Status PENDING -> PAID -> DONE",
                "• Cetak InvoicePage & Ekspor",
                "• Live Chat pelanggan (ChatPage)",
            ],
        ),
        (
            675, (5, 150, 105), (209, 250, 229),
            "Modul B: Katalog & Promo",
            [
                "• ProductFormPage & ProductsPage",
                "• Upload gambar -> WebP 1080px",
                "• Varian kombinasi JSON & PO",
                "• Kelola Kategori (CategoriesPage)",
                "• Kelola Kupon (CouponsPage)",
                "• Event Flash Sale (EventsPage)",
            ],
        ),
        (
            1115, (217, 119, 6), (254, 243, 199),
            "Modul C: Laporan & Analitik",
            [
                "• ReportsPage (ReportController)",
                "• KPI Growth & Revenue Bersih",
                "• Top Produk, Kategori & Mitra",
                "• Grafik Jam Sibuk & Tren Harian",
                "• Loyalitas Pelanggan (Tier)",
                "• Ekspor Excel (.xlsx) & PDF",
            ],
        ),
        (
            1545, (124, 58, 237), (237, 233, 254),
            "Modul D: Super Admin Only",
            [
                "• Guard: role:super_admin",
                "• UsersPage: CRUD, Ban, ForceLogout",
                "• MitraPage: CRUD Partner BC",
                "• SettingsPage: Logo, QRIS, Store",
                "• LogsPage: Audit Trail & Device",
                "• Revoke / Unrevoke Device Admin",
            ],
        ),
    ]

    for mx, col, light, mtitle, bullets in modules:
        x1, x2 = mx - 190, mx + 190
        y1, y2 = 485, 845
        draw_round_box(draw, (x1, y1, x2, y2), radius=14, fill=(255, 255, 255), outline=col, width=3)
        draw.rounded_rectangle((x1, y1, x2, y1 + 48), radius=14, fill=col)
        draw.rectangle((x1, y1 + 32, x2, y1 + 48), fill=col)
        draw_centered_lines(draw, mx, y1 + 24, [mtitle], fnt(FONT_BOLD, 16), (255, 255, 255))

        ty = y1 + 66
        for b in bullets:
            draw.text((x1 + 18, ty), b, font=f_s, fill=(30, 41, 59))
            ty += 42

        # Down arrow to merge bar
        draw_arrow(draw, [(mx, y2), (mx, 905)])

    # Merge bar & End node
    draw.line([(245, 905), (1545, 905)], fill=(71, 85, 105), width=3)
    draw_arrow(draw, [(900, 905), (900, 945)])
    draw_round_box(draw, (650, 945, 1150, 1020), radius=35, fill=(15, 23, 42), outline=(124, 58, 237), width=3)
    draw_centered_lines(draw, 900, 982, ["SELESAI / LOGOUT", "Catat ActivityLogService & Hapus Token Sanctum"], f_t, (255, 255, 255))

    img.save(out_path, "PNG", optimize=True)
    print(f"[OK] Flowchart Admin dibuat: {out_path}")


if __name__ == "__main__":
    p1 = os.path.join(DIAG_DIR, "01_mindmap_sistem_mitraxnine.png")
    p2 = os.path.join(DIAG_DIR, "02_flowchart_pelanggan_mitraxnine.png")
    p3 = os.path.join(DIAG_DIR, "03_flowchart_admin_mitraxnine.png")
    xmind_dok = os.path.join(DOK_DIR, "MindMap_Sistem_MitraXNine.xmind")
    xmind_kumpul = os.path.join(KUMPUL_DIR, "MindMap_Sistem_MitraXNine.xmind")

    render_mindmap_png(p1)
    render_flowchart_customer(p2)
    render_flowchart_admin(p3)
    build_xmind_file(xmind_dok, p1)
    build_xmind_file(xmind_kumpul, p1)
