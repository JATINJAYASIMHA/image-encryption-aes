from image_crypto import encrypt_image

image = input("Enter image path: ")
output = input("Enter encrypted output file name: ")
password = input("Enter password: ")

encrypt_image(image, output, password)
print("Image encrypted successfully")
