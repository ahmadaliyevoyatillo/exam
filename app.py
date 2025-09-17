import sqlite3
from flask import Flask,jsonify,render_template,request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def add_to():
    con = sqlite3.connect("data.db")
    cursor = con.cursor()

    cursor.execute("CREATE TABLE IF NOT EXISTS product (name TEXT, price INT, about TEXT, color TEXT, typed TEXT, card_price INT)")
    con.commit()
    con.close()

    return con

add_to()

@app.route('/product', methods=["GET"])
def mirror_view():
    con = sqlite3.connect("data.db")
    cursor = con.cursor()

    cursor.row_factory = sqlite3.Row

    cursor.execute("SELECT * FROM product")
    row = cursor.fetchall()
    product = [dict(rows) for rows in row]
    return jsonify(product)
    



@app.route('/', methods=["GET"])
def home_view():
    return render_template("form.html")

@app.route('/product', methods=["POST"])
def login_view():       
        name = request.form.get("name")
        price = request.form.get("price")
        about = request.form.get("about")
        color = request.form.get("color")
        typed = request.form.get("type")
        card_price = request.form.get("card_price")


        con = sqlite3.connect("data.db")
        cursor = con.cursor()
        cursor.execute("INSERT INTO product (name,price,about,color,typed,card_price) VALUES (?,?,?,?,?,?)", 
                                    (name,price,about,color,typed,card_price))
        con.commit()
        con.close()

        return jsonify({"status": "success", "message": "Qo'shildi"})
     
@app.route('/cards', methods=["GET"])
def tom_view():
    return render_template("card.html")

if __name__ == "__main__":
    app.run(debug=True)