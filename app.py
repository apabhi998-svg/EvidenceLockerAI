from flask import Flask, render_template, request, redirect
import sqlite3
import random
import hashlib
import os

from blockchain import Blockchain
from ai_detector import detect_fake

app = Flask(__name__)

generated_otp = ""

blockchain = Blockchain()

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def login():
    return render_template("login.html")


@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/create_user", methods=["POST"])
def create_user():

    name = request.form["name"]
    email = request.form["email"]
    password = request.form["password"]
    role = request.form["role"]

    ai_id = "AI" + str(random.randint(10000,99999))

    conn = sqlite3.connect("database/db.sqlite3")
    cursor = conn.cursor()

    cursor.execute("INSERT INTO users(name,email,password,role,ai_id) VALUES(?,?,?,?,?)",
                   (name,email,password,role,ai_id))

    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/send_otp", methods=["POST"])
def send_otp():

    global generated_otp

    email = request.form["email"]

    generated_otp = str(random.randint(100000,999999))

    print("OTP:", generated_otp)

    return render_template("otp.html")


@app.route("/verify_otp", methods=["POST"])
def verify():

    user_otp = request.form["otp"]

    if user_otp == generated_otp:
        return render_template("dashboard.html")
    else:
        return "Invalid OTP"


@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["file"]

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    data = open(filepath,"rb").read()

    hash_value = hashlib.sha256(data).hexdigest()

    ai_result = detect_fake(filepath)

    block_hash = blockchain.add_block(hash_value)

    return f"""
    <h2>Evidence Uploaded</h2>
    File: {file.filename} <br>
    Hash: {hash_value} <br>
    AI Result: {ai_result} <br>
    Blockchain Hash: {block_hash}
    """


app.run(debug=True)