import pytesseract
from PIL import Image

print("Script started...")

image = Image.open("DL.png")
print("Image loaded")

text = pytesseract.image_to_string(image)

print("OCR Output:")
print(repr(text))   # IMPORTANT


