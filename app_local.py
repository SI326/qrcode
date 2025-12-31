from flask import Flask, render_template, request, url_for
import qrcode
import os

app = Flask(__name__)

# Ensure the folder for saving QR codes exists
os.makedirs(os.path.join("static", "qrcodes"), exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    qr_code_image = None
    if request.method == "POST":
        data = request.form.get("data")
        if data:
            # Generate QR Code
            img = qrcode.make(data)
            qr_filename = "qrcodes/generated_qr.png"
            qr_path = os.path.join("static", qr_filename)
            img.save(qr_path)
            qr_code_image = qr_filename
    return render_template("index.html", qr_code_image=qr_code_image)

if __name__ == "__main__":
    app.run(debug=True)
