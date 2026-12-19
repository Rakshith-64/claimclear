import fitz  # PyMuPDF
from google import genai
from google.genai import types
from config import GEMINI_API_KEY, GEMINI_MODEL


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extracts text from a PDF with [Page X] markers using PyMuPDF."""
    text_parts = []
    with fitz.open(stream=file_bytes, filetype="pdf") as doc:
        for idx, page in enumerate(doc, start=1):
            page_text = page.get_text("text").strip()
            if page_text:
                text_parts.append(f"[Page {idx}]\n{page_text}")
            else:
                text_parts.append(f"[Page {idx}]\n[No selectable text found — scanned page may need OCR]")
    return "\n\n".join(text_parts)


def extract_text_from_image(file_bytes: bytes, mime_type: str, demo_mode: bool = False) -> str:
    """Extracts text from an image using Gemini multimodal OCR, or returns a notice in demo mode."""
    if demo_mode or not GEMINI_API_KEY:
        return (
            "[Image Uploaded — OCR skipped in Demo Mode or without GEMINI_API_KEY. "
            "Add your API key in .env to enable automatic image text extraction.]"
        )
    client = genai.Client(api_key=GEMINI_API_KEY)
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=[
            types.Part.from_bytes(data=file_bytes, mime_type=mime_type),
            "Transcribe all readable text from this healthcare/insurance document image accurately. "
            "Do not invent or summarize missing text.",
        ],
    )
    return f"[Page 1 - Image OCR]\n{(response.text or '').strip()}"
