import qrcode

# Use your LIVE deployed site link
url = "https://your-project-name.vercel.app"

qr = qrcode.make(url)
qr.save("site_qr.png")

print(f"✅ QR Code saved for {url}")

