from flask import Flask, request, jsonify, send_file
from openpyxl import load_workbook
import os, io, datetime, re

app = Flask(__name__)

TEMPLATE_PATH = os.path.join(os.path.dirname(__file__), "template.xlsx")

def get_nomor_urut():
    """Generate nomor penawaran otomatis berdasarkan tanggal"""
    now = datetime.datetime.now()
    bulan_romawi = {
        1:"I",2:"II",3:"III",4:"IV",5:"V",6:"VI",
        7:"VII",8:"VIII",9:"IX",10:"X",11:"XI",12:"XII"
    }
    return f"/{ bulan_romawi[now.month]}/PNW-WUM/{now.year}"

def get_tanggal_indonesia():
    """Tanggal format Indonesia: Batam, DD Bulan YYYY"""
    now = datetime.datetime.now()
    bulan = {
        1:"Januari",2:"Februari",3:"Maret",4:"April",
        5:"Mei",6:"Juni",7:"Juli",8:"Agustus",
        9:"September",10:"Oktober",11:"November",12:"Desember"
    }
    return f"Batam, {now.day} {bulan[now.month]} {now.year}"

@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No data received"}), 400

    # Ambil data dari request
    nama_perusahaan = data.get("nama_perusahaan", "-")
    attn            = data.get("attn", "-")
    telp            = data.get("telp", "-")
    produk          = data.get("produk", "-")
    spesifikasi     = data.get("spesifikasi", "-")
    qty             = data.get("qty", 1)
    satuan          = data.get("satuan", "Unit")

    # Load template
    wb = load_workbook(TEMPLATE_PATH)
    ws = wb["Quotation"]

    # Isi data ke sel yang sudah dipetakan
    ws["H9"]  = get_tanggal_indonesia()
    ws["B10"] = get_nomor_urut()
    ws["B12"] = f" : {nama_perusahaan}"
    ws["B13"] = f" : {attn}"
    ws["B15"] = f" : {telp}"

    # Isi baris produk pertama (row 18)
    ws["B18"] = produk
    ws["C18"] = spesifikasi
    ws["G18"] = int(qty) if str(qty).isdigit() else qty
    ws["H18"] = satuan
    ws["I18"] = 0  # Harga diisi manual

    # Simpan ke buffer
    buffer = io.BytesIO()
    wb.save(buffer)
    buffer.seek(0)

    # Nama file output
    nama_file = re.sub(r'[^a-zA-Z0-9]', '_', nama_perusahaan)
    filename = f"Penawaran_{nama_file}_{datetime.datetime.now().strftime('%d%m%Y')}.xlsx"

    return send_file(
        buffer,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        as_attachment=True,
        download_name=filename
    )

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "message": "Weichai Bot Server Running"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
