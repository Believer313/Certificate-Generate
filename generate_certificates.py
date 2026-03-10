# =========================================
# generate_certificates.py
# This program creates certificates for
# every student in the CSV file.
# =========================================

# --- Import the tools we need ---
import os                        # for working with files and folders
import io                        # for handling image in memory
import csv                       # for reading the CSV file

from PIL import Image, ImageDraw, ImageFont       # for editing the certificate image
from reportlab.lib.pagesizes import A4, landscape # for PDF page size
from reportlab.pdfgen import canvas as pdf_canvas # for creating PDF


# =========================================
# SETTINGS — change these if your file
# names or folder names are different
# =========================================

TEMPLATE_PATH = "template/certificate_template.jpg"  # your certificate image
CSV_PATH      = "input/students.csv"                 # your student data
OUTPUT_DIR    = "output/"                            # where PDFs will be saved

# Text positions on the certificate
# y = vertical position (increase to move DOWN, decrease to move UP)
# font_size = size of the text
# color = text color in hex
# centered = True means text is centered horizontally

TEXT_POSITIONS = {

    "name": {
        "y"        : 320,
        "font_size": 65,
        "color"    : "#1a1a2e",
        "centered" : True,
    },

    "course": {
        "y"        : 420,
        "font_size": 28,
        "color"    : "#2c2c2c",
        "centered" : True,
    },

    "date": {
        "y"        : 470,
        "font_size": 24,
        "color"    : "#2c2c2c",
        "centered" : True,
    },

    "grade": {
        "y"        : 470,
        "font_size": 24,
        "color"    : "#2c2c2c",
        "centered" : False,
        "x"        : 620,
    },

}


# =========================================
# STEP 1 - LOAD A FONT
# =========================================
# This function loads a text font so we
# can write on the certificate image.

def load_font(size):

    # List of fonts to try one by one
    fonts_to_try = [
        "C:/Windows/Fonts/Georgia.ttf",      # Windows
        "C:/Windows/Fonts/times.ttf",        # Windows
        "/Library/Fonts/Georgia.ttf",        # Mac
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",  # Linux
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",       # Linux
    ]

    # Try each font path one by one
    for font_path in fonts_to_try:
        if os.path.exists(font_path):
            return ImageFont.truetype(font_path, size)

    # If no font found anywhere, use PIL default
    return ImageFont.load_default()


# =========================================
# STEP 2 - WRITE TEXT ON THE CERTIFICATE
# =========================================
# This function writes one piece of text
# (like name or course) on the certificate.

def write_text(draw, text, settings, image_width):

    # Load the font with the correct size
    font  = load_font(settings["font_size"])
    color = settings["color"]
    y     = settings["y"]

    # If centered is True, calculate the center x position
    if settings["centered"] == True:
        bbox       = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        x          = (image_width - text_width) // 2

    else:
        # Use the fixed x position from settings
        x = settings["x"]

    # Write the text onto the image
    draw.text((x, y), text, fill=color, font=font)


# =========================================
# STEP 3 - SAVE IMAGE AS PDF
# =========================================
# This function converts our finished
# certificate image into a PDF file.

def save_as_pdf(image, output_path):

    # A4 landscape page size in points
    page_width, page_height = landscape(A4)

    # Scale image to fit inside the PDF page
    scale      = min(page_width / image.width, page_height / image.height)
    new_width  = int(image.width  * scale)
    new_height = int(image.height * scale)
    image      = image.resize((new_width, new_height), Image.LANCZOS)

    # Save the image into memory (not a file)
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)

    # Calculate position to center image on the page
    x = (page_width  - new_width)  / 2
    y = (page_height - new_height) / 2

    # Create the PDF and draw the image on it
    pdf = pdf_canvas.Canvas(output_path, pagesize=landscape(A4))
    pdf.drawImage(pdf_canvas.ImageReader(buffer), x, y,
                  width=new_width, height=new_height)
    pdf.save()


# =========================================
# STEP 4 - CREATE ONE CERTIFICATE
# =========================================
# This function creates a certificate
# for one single student.

def create_certificate(student_data, number):

    # Get each detail of the student from CSV row
    name   = student_data["student_name"].strip()
    course = student_data["course"].strip()
    date   = student_data["date"].strip()
    grade  = student_data["grade"].strip()

    print(f"  [{number}] Creating certificate for: {name}")

    # Open a fresh copy of the template image
    image = Image.open(TEMPLATE_PATH).convert("RGB")
    draw  = ImageDraw.Draw(image)
    W     = image.width

    # Write all student details onto the certificate
    write_text(draw, name,              TEXT_POSITIONS["name"],   W)
    write_text(draw, course,            TEXT_POSITIONS["course"], W)
    write_text(draw, f"Date: {date}",   TEXT_POSITIONS["date"],   W)
    write_text(draw, f"Grade: {grade}", TEXT_POSITIONS["grade"],  W)

    # Build the output file name and path
    file_name = name.replace(" ", "_") + "_Certificate.pdf"
    save_path = os.path.join(OUTPUT_DIR, file_name)

    # Save the certificate as PDF
    save_as_pdf(image, save_path)

    print(f"         Saved → {save_path}")


# =========================================
# STEP 5 - MAIN PROGRAM STARTS HERE
# =========================================

print("\n--- Certificate Generator ---\n")

# Check if the template image exists
if not os.path.exists(TEMPLATE_PATH):
    print(f"Error: Template image not found!")
    print(f"Please put your certificate image at: {TEMPLATE_PATH}")
    exit()

# Check if the CSV file exists
if not os.path.exists(CSV_PATH):
    print(f"Error: CSV file not found!")
    print(f"Please put your students CSV at: {CSV_PATH}")
    exit()

# Create the output folder if it does not exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Read all students from the CSV file
all_students = []
with open(CSV_PATH, newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        all_students.append(row)

print(f"Found {len(all_students)} students in CSV\n")

# Loop through every student and create their certificate
for i, student in enumerate(all_students, start=1):
    create_certificate(student, i)

print(f"\n--- Done! {len(all_students)} certificates saved in output/ folder ---\n")