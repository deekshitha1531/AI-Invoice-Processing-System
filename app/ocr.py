
import easyocr
import pymupdf
import numpy as np
from PIL import Image
import io

# Initialize EasyOCR
reader = easyocr.Reader(['en'], gpu=False)


def extract_text(file_path):
    extracted_text = ""

    if file_path.lower().endswith(".pdf"):

        # Open PDF
        pdf_document = pymupdf.open(file_path)

        for page in pdf_document:
            # Convert PDF page into image
            pix = page.get_pixmap()
            image_bytes = pix.tobytes("png")

            image = Image.open(io.BytesIO(image_bytes))
            image_array = np.array(image)

            # Extract text using EasyOCR
            results = reader.readtext(image_array, detail=0)

            extracted_text += "\n".join(results) + "\n"

        pdf_document.close()

    else:
        # Read JPG or PNG image
        results = reader.readtext(file_path, detail=0)
        extracted_text = "\n".join(results)

    return extracted_text
