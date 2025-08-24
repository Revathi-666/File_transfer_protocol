File Transfer Protocol (Flask + QR Code)

This project is a simple file transfer web application built with Flask.
It allows users to upload and download files over a local network, and also supports QR code generation for easy file sharing.

🚀 Features

Upload and download files via web browser.

QR code generation for file access.

Runs on Flask (Python web framework).

Easy to run on localhost.

🛠️ Installation

Clone this repository:

git clone https://github.com/Revathi-666/File_transfer_protocol.git
cd File_transfer_protocol


(Optional) Create a virtual environment:

python -m venv venv
venv\Scripts\activate   # On Windows
source venv/bin/activate # On Linux/Mac


Install dependencies:

pip install -r requirements.txt

▶️ Running the App

Start the Flask server:

python app.py


Open your browser and go to:

http://localhost:8010


Upload and download files easily! 🎉

📂 Project Structure
File_transfer_protocol/
│── app.py               # Main Flask app
│── file-transfer.py      # Additional script
│── templates/            # HTML templates
│── uploads/              # Uploaded files
│── static/               # (Optional) static assets
│── requirements.txt      # Python dependencies
│── README.md             # Documentation

📦 Requirements

Make sure you have Python 3.8+ installed.

Dependencies (in requirements.txt):

flask
pyqrcode
pypng

🙌 Contributors

Developed as part of Hackathon project.
