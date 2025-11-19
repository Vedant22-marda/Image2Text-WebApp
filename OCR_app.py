import os
from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import pytesseract
from PIL import Image

app = Flask(__name__)

# Save uploads inside static/uploads folder
UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["file"]

        if file:
            filename = secure_filename(file.filename)
            image_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            file.save(image_path)

            # Extract text using Tesseract
            text = pytesseract.image_to_string(Image.open(image_path))

            return render_template("result.html",
                                   extracted_text=text,
                                   uploaded_image=filename)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
