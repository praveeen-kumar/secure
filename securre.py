import os

def xor_file(input_file, output_file, key):
    with open(input_file, "rb") as f:
        data = f.read()

    key_bytes = key.encode()

    encrypted = bytearray()
    for i in range(len(data)):
        encrypted.append(data[i] ^ key_bytes[i % len(key_bytes)])

    with open(output_file, "wb") as f:
        f.write(encrypted)

    print("Operation completed successfully!")

while True:
    print("\nSecure File Sharing System")
    print("1. Encrypt File")
    print("2. Decrypt File")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        filename = "C:\msd1\download.11.jpg"
        if os.path.exists(filename):
            key = input("Enter secret key: ")
            xor_file(filename, filename + ".enc", key)
            print("Encrypted file:", filename + ".enc")
        else:
            print("File not found!")

    elif choice == "2":
        filename = input("Enter encrypted file name: ")
        if os.path.exists(filename):
            key = input("Enter secret key: ")
            output = filename.replace(".enc", "_decrypted")
            xor_file(filename, output, key)
            print("Decrypted file:", output)
        else:
            print("File not found!")

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")