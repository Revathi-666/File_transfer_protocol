from flask import Flask, render_template, request, redirect, url_for, send_from_directory
import os
import socket
import webbrowser
import pyqrcode
from pyqrcode import QRCode
import base64
from io import BytesIO

app = Flask(__name__)

UPLOADS_DIR = "uploads"
app.config['UPLOAD_FOLDER'] = UPLOADS_DIR
PORT = 8010

# Create uploads directory if it doesn't exist
if not os.path.exists(UPLOADS_DIR):
    os.makedirs(UPLOADS_DIR)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'file' not in request.files:
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            return redirect(request.url)
        if file:
            filename = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filename)

    # List the uploaded files
    uploaded_files = []
    if os.path.exists(UPLOADS_DIR):
        uploaded_files = os.listdir(UPLOADS_DIR)
    
    # Generate the IP address and QR code
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    IP = "http://" + s.getsockname()[0] + ":" + str(PORT)
    link = IP
    
    # Generate QR code as PNG in memory
    url = pyqrcode.create(link)
    buffer = BytesIO()
    url.png(buffer, scale=8)
    buffer.seek(0)
    
    # Convert to base64 for embedding in HTML
    qr_code_base64 = base64.b64encode(buffer.getvalue()).decode()
    
    return render_template('index.html', uploaded_files=uploaded_files, link=link, qr_code=qr_code_base64)

@app.route('/download/<filename>')
def download_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=True)

if __name__ == '__main__':
    print(f"Starting Flask server on port {PORT}")
    print(f"Access the app at: http://localhost:{PORT}")
    app.run(host='0.0.0.0', port=PORT, debug=True)
