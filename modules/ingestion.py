import pymupdf
import pytesseract
from PIL import Image

def extract_pdf_text(pdf_path):

    document = pymupdf.open(pdf_path)

    extracted_pages = []

    for page_number, page in enumerate(document, start=1):

        text = page.get_text()

        extracted_pages.append({
            "page": page_number,
            "text": text
        })

    document.close()

    return extracted_pages
def detect_pdf_type(extracted_pages):

    page_types = []

    for page in extracted_pages:

        if page["text"].strip():
            page_types.append("digital")

        else:
            page_types.append("scanned")

    if all(p == "digital" for p in page_types):
        return "digital"

    elif all(p == "scanned" for p in page_types):
        return "scanned"

    else:
        return "mixed"
def extract_text_using_ocr(pdf_path):

    document = pymupdf.open(pdf_path)

    extracted_pages = []

    for page_number, page in enumerate(document, start=1):

        pix = page.get_pixmap(dpi=300, alpha=False)
        image = Image.frombytes(
            "RGB",
            [pix.width, pix.height],
            pix.samples
        )

        text = pytesseract.image_to_string(image)

        extracted_pages.append({
            "page": page_number,
            "text": text
        })

    document.close()

    return extracted_pages
def process_pdf(pdf_path):

    document = pymupdf.open(pdf_path)

    extracted_pages = []
    page_types = []

    for page_number, page in enumerate(document, start=1):

        text = page.get_text()

        if text.strip():

            method = "pdf_text"
            page_type = "digital"

        else:

            pix = page.get_pixmap(dpi=300, alpha=False)

            image = Image.frombytes(
                "RGB",
                [pix.width, pix.height],
                pix.samples
            )

            text = pytesseract.image_to_string(image)

            method = "ocr"
            page_type = "scanned"

        page_types.append(page_type)

        extracted_pages.append({
            "page": page_number,
            "text": text,
            "method": method
        })

    document.close()

    if all(p == "digital" for p in page_types):
        pdf_type = "digital"

    elif all(p == "scanned" for p in page_types):
        pdf_type = "scanned"

    else:
        pdf_type = "mixed"

    return {
        "pdf_type": pdf_type,
        "pages": extracted_pages
    }