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
name = input("Enter the file name to save the QR code image: ")
file_extension = input("Enter the file extension (.png, .jpg): ")

# Validate extension
if file_extension not in [".png", ".jpg"]:
    print("Invalid file extension! Please enter .png or .jpg")
    exit()   # stop program

# Correct file path
file_path = f"C:\\Users\\ketki\\OneDrive\\Desktop\\{name}{file_extension}"

# Generate QR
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
