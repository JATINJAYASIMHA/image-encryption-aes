# Task 3 – Image Encryption Using Cryptographic Algorithms

## Overview
This project implements secure image encryption and decryption using
symmetric cryptography. The goal of the project is to ensure that image
files can only be accessed by authorized users who possess the correct
secret key.

The project is implemented using Python and demonstrates practical
cryptographic concepts such as AES encryption, random initialization
vectors, and password-based key derivation.

---

## Objectives
- Encrypt image files securely
- Decrypt encrypted images back to their original form
- Use strong cryptographic algorithms
- Ensure different encrypted outputs for different executions
- Demonstrate secure key handling

---

## Cryptographic Design
- **Algorithm**: AES-256 (Advanced Encryption Standard)
- **Mode of Operation**: CBC (Cipher Block Chaining)
- **Key Size**: 256 bits
- **Key Derivation**: PBKDF2 with SHA-256
- **Salt**: Randomly generated for each encryption
- **Initialization Vector (IV)**: Randomly generated for each image

Random salt and IV ensure that encrypting the same image multiple times
produces different encrypted outputs.

---

## Project Structure
image_encryption_project/
├── image_crypto.py
├── encrypt_image.py
├── decrypt_image.py
├── README.md
└── sample_images/
└── hi.jpg


---

## File Description
- **image_crypto.py**  
  Contains core cryptographic logic for image encryption and decryption.

- **encrypt_image.py**  
  Command-line script to encrypt an image file using a password.

- **decrypt_image.py**  
  Command-line script to decrypt an encrypted image file using the same password.

- **sample_images/**  
  Contains a sample image used for testing.

---

## How to Run the Project

### 1. Encrypt an Image
```bash
python3 encrypt_image.py

Enter image path: sample_images/hi.jpg
Enter encrypted output file name: encrypted.img
Enter password: secret123

python3 decrypt_image.py

Enter encrypted file path: encrypted.img
Enter output image name: decrypted.jpg
Enter password: secret123

##Output

The encrypted image is stored as a binary file and cannot be viewed.

The decrypted image is restored exactly to its original form when the
correct password is provided.

##Security Features

Strong AES-256 encryption

Random IV for every encryption

Password-based key derivation using PBKDF2

Binary-safe encryption and decryption
