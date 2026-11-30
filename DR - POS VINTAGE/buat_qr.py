import qrcode

url = "https://maps.app.goo.gl/han1gPKfK3kSAo4D9"  # link Google Maps
qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=4
)
qr.add_data(url)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save("lokasiGKN.png")
