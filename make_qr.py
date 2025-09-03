import qrcode
import socket

# Automatically get your local IP
hostname = socket.gethostname()
local_ip = socket.gethostbyname(hostname)

# Your project path on live server
url = f"http://{local_ip}:5500/dhichkaun-main/"

# Generate QR code
img = qrcode.make(url)
img.save("qr.png")

print(f"✅ QR code saved as qr.png for {url}")
