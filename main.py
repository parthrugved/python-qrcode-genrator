# import qrcode 

# url = input("Enter the URL to generate a QR code: ")

# file_path = "C:\\Users\\ketki\\OneDrive\\Desktop\\qrcode.png"

# qr = qrcode.QRCode()
# qr.add_data(url)


# img = qr.make_img()

# img.save(file_path)

# print(f"QR code generated and saved to {file_path}")
 

import qrcode 

url = input("Enter the URL to generate a QR code: ")

file_path = "C:\\Users\\ketki\\OneDrive\\Desktop\\qrcode.png"

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4
)

qr.add_data(url)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")

img.save(file_path)

print(f"QR code generated and saved to {file_path}")
