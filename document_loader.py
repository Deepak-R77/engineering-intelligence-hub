from pathlib import Path
import pymupdf
import pytesseract
from PIL import Image
import io

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

def load_document(file_path):
    file_path = Path(file_path)
    source = file_path.name

    if not file_path.exists():
        raise FileNotFoundError("File not found")

    extension = file_path.suffix.lower()

    if extension == ".pdf":
        return extraction(file_path),source

    elif extension == ".txt":
        return file_path.read_text(encoding="utf-8"),source

    else:
        raise ValueError("Unsupported file type")




def extraction(file_path):

    documents = []

    try:
        with pymupdf.open(file_path) as doc:

            print("PDF filename:", file_path.name)

            if doc.needs_pass:
                authenticated = doc.authenticate("")

                if not authenticated:
                    raise ValueError(
                        f"PDF is password-protected: {file_path.name}. "
                        "Please upload an unlocked PDF."
                    )

            for page_number, page in enumerate(doc):

                text = page.get_text().strip()

                if not text:

                    print(f"Page {page_number + 1}: Using OCR...")

                    pix = page.get_pixmap(dpi=200)

                    image = Image.open(
                        io.BytesIO(pix.tobytes("png"))
                    )

                    text = pytesseract.image_to_string(image)

                else:
                    print(
                        f"Page {page_number + 1}: "
                        "Normal text extraction."
                    )

                documents.append(text)

    except (pymupdf.FileDataError, RuntimeError) as error:
        raise ValueError(
            f"Unable to read PDF {file_path.name}: {error}"
        ) from error

    return "\n".join(documents)