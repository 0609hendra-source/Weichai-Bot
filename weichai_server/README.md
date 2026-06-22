# Weichai Bot Server

Server Python untuk generate file Excel penawaran otomatis dari bot Telegram via Make.com.

## Cara Deploy ke Railway.app

1. Daftar di https://railway.app (gratis)
2. Klik "New Project" → "Deploy from GitHub"
3. Upload semua file ini ke GitHub repo baru (gratis)
4. Railway otomatis detect dan deploy

## Endpoint

### POST /generate
Menerima data JSON dan mengembalikan file Excel.

**Request Body:**
```json
{
  "nama_perusahaan": "PT. Pelayaran Nusantara",
  "attn": "Bpk. Ahmad",
  "telp": "081234567890",
  "produk": "Weichai WP6 Marine Engine",
  "spesifikasi": "6 Silinder, 200 HP, 1800 RPM",
  "qty": "2",
  "satuan": "Unit"
}
```

### GET /health
Cek status server.

## File yang diperlukan
- app.py
- requirements.txt
- Procfile
- template.xlsx (template Excel penawaran)
