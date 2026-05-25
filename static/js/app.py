from flask import Flask, render_template, jsonify

app = Flask(__name__)

# =========================
# ROUTES HTML
# =========================

@app.route('/')
def home():
    return render_template('trangchu.html')


@app.route('/phan-tich')
def phan_tich():
    return render_template('ketqua.html')


@app.route('/so-sanh')
def so_sanh():
    return render_template('sosanh.html')


# =========================
# API THÔNG TIN CỔ PHIẾU
# =========================

@app.route('/api/thong-tin/<ma_cp>')
def thong_tin(ma_cp):
    return jsonify({
        "ma": ma_cp,
        "ten_cong_ty": "Công ty Cổ phần Sữa Việt Nam",
        "gia_hien_tai": 67.5,
        "thay_doi_phan_tram": 1.81,
        "khoi_luong": 1234567,
        "von_hoa": 142000,
        "nganh": "Thực phẩm & Đồ uống",
        "san": "HOSE"
    })


# =========================
# API GIÁ LỊCH SỬ
# =========================

@app.route('/api/gia-lich-su/<ma_cp>')
def gia_lich_su(ma_cp):
    return jsonify([
        {
            "date": "2025-05-01",
            "close": 65,
            "volume": 1000000
        },
        {
            "date": "2025-05-02",
            "close": 66,
            "volume": 1100000
        },
        {
            "date": "2025-05-03",
            "close": 67,
            "volume": 1200000
        },
        {
            "date": "2025-05-04",
            "close": 68,
            "volume": 1300000
        },
        {
            "date": "2025-05-05",
            "close": 67.5,
            "volume": 1250000
        }
    ])


# =========================
# CHẠY FLASK
# =========================

if __name__ == '__main__':
    app.run(debug=True)