OCR Web App (Flask + Tesseract)

A simple and clean OCR (Optical Character Recognition) web application
built using **Flask**, **Python**, and **Tesseract OCR**.

This app allows users to upload an image containing text or diagrams.\
The backend extracts the text from the image using Tesseract, and the
frontend displays:

-   Extracted text\
-   The original uploaded image (including any diagrams)

------------------------------------------------------------------------

Features

-   Upload any JPG/PNG image
-   Extract text from the image using Tesseract OCR
-   Display the extracted text
-   Show the original uploaded image alongside the OCR result
-   Simple Flask structure

------------------------------------------------------------------------

Project Structure

    .
    ├── OCR_app.py
    ├── static
    │   └── uploads
    ├── templates
    │   ├── index.html
    │   └── result.html
    └── README.md

------------------------------------------------------------------------

Requirements

Install Python dependencies:

    pip install flask pillow pytesseract

Install Tesseract OCR Engine

->Windows

Download installer:\
https://github.com/UB-Mannheim/tesseract/wiki

->macOS

    brew install tesseract

->Linux

    sudo apt install tesseract-ocr

------------------------------------------------------------------------

Run the App

    python OCR_app.py

The app will start at:

    http://127.0.0.1:5000/

------------------------------------------------------------------------

Usage

1.  Open the app in your browser\
2.  Upload an image\
3.  Click **Upload**\
4.  View:
    -   Extracted text\
    -   The original image

------------------------------------------------------------------------

Tech Stack

-   Python
-   Flask
-   Tesseract OCR
-   HTML Templates (Jinja2)

------------------------------------------------------------------------

License

MIT License

------------------------------------------------------------------------

Author

Developed by Vedant.
