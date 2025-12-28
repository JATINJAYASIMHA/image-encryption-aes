from image_crypto import decrypt_image

file = input("Enter encrypted file path: ")
output = input("Enter output image name: ")
password = input("Enter password: ")

decrypt_image(file, output, password)
print("Image decrypted successfully")
