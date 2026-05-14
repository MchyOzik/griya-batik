from flask import Flask, render_template, request, jsonify
import pymysql

app = Flask(__name__)

# =========================
# KONEKSI DATABASE
# =========================

db = pymysql.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password="root",
    database="larasanom"
)

# =========================
# ROUTE
# =========================

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/shop")
def shop():
    return render_template("shop.html")

@app.route("/shop2")
def shop2():
    return render_template("shop2.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/location")
def location():
    return render_template("location.html")

@app.route("/developer")
def developer():
    return render_template("developer.html")

# =========================
# CHECKOUT
# =========================

@app.route("/checkout", methods=["POST"])
def checkout():

    data = request.json

    cursor = db.cursor()

    sql = """
    INSERT INTO orders
    (nama, email, phone, alamat, produk, jumlah, harga, total, payment)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        data["nama"],
        data["email"],
        data["phone"],
        data["alamat"],
        data["produk"],
        data["jumlah"],
        data["harga"],
        data["total"],
        data["payment"]
    )

    cursor.execute(sql, values)
    db.commit()

    return jsonify({
        "success": True
    })

# =========================

if __name__ == "__main__":
    app.run(debug=True)