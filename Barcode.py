import barcode
from barcode.writer import ImageWriter
import os
import random
import string

def generate_random_code(length=6):
    characters = string.ascii_uppercase + string.digits
    return ''.join(random.choices(characters, k=length))

def get_project_folder():
    # Returns the folder where this script is located
    return os.path.dirname(os.path.abspath(__file__))

def generate_barcode(code_data, filename_suffix):
    BarcodeClass = barcode.get_barcode_class('code128')

    # Set path to project folder
    project_folder = get_project_folder()
    filename = f"barcode_{filename_suffix}"
    full_path = os.path.join(project_folder, filename)

    # Generate and save barcode
    code = BarcodeClass(code_data, writer=ImageWriter())
    barcode_path = code.save(full_path)

    print(f"\n✅ Barcode saved to: {barcode_path}")
    print(f"📦 Encoded data: {code_data}\n")

    # Open the image using default viewer
    os.system(f'start {barcode_path}')  # Windows

# 🔄 Generate random code
random_code = generate_random_code()

# 🖼️ Generate barcode with only the random code
generate_barcode(random_code, random_code)