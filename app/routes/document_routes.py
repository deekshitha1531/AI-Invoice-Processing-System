
from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
import uuid
import imghdr
import filetype

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

UPLOAD_DIR = Path(__file__).resolve().parent.parent / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".pdf", ".jpg", ".jpeg", ".png"}


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    file_extension = Path(file.filename).suffix.lower()

    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, JPG, JPEG and PNG files are allowed"
        )

    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = UPLOAD_DIR / unique_filename

    file_content = await file.read()

    kind = filetype.guess(file_content)
    allowed_mime_types = {
        "application/pdf",
        "image/jpeg",
        "image/png"
        }
    if kind is None or kind.mime not in allowed_mime_types:
        raise HTTPException(
            status_code=400,
            detail="Invalid file content. Upload a valid PDF, JPG or PNG."
            )

    MAX_FILE_SIZE = 5 * 1024 * 1024
    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size must not exceed 5 MB"
            )

    if not file_content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty"
        )

    with open(file_path, "wb") as uploaded_file:
        uploaded_file.write(file_content)

    return {
        "message": "Document uploaded successfully",
        "original_filename": file.filename,
        "stored_filename": unique_filename
    }



# POST - Extract text from an uploaded document
@router.post("/extract-text/{filename}")
def extract_document_text(filename: str):

    # Import OCR function when needed
    from app.ocr import extract_text

    # Locate uploaded document
    file_path = UPLOAD_DIR / filename

    if not file_path.is_file() or file_path.parent != UPLOAD_DIR:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    # Extract text
    extracted_text = extract_text(str(file_path))

    if not extracted_text.strip():
        raise HTTPException(
            status_code=422,
            detail="No text could be extracted from the document"
        )

    return {
        "filename": filename,
        "extracted_text": extracted_text
    }
