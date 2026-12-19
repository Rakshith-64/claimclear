from typing import Dict, Any
from utils.pdf_reader import extract_text_from_pdf, extract_text_from_image


def process_uploaded_file(uploaded_file, demo_mode: bool = False) -> Dict[str, Any]:
    """Reads an uploaded Streamlit file in memory and returns extracted text metadata."""
    file_bytes = uploaded_file.getvalue()
    filename = uploaded_file.name
    lower = filename.lower()

    if lower.endswith(".pdf"):
        text = extract_text_from_pdf(file_bytes)
    elif lower.endswith(".png"):
        text = extract_text_from_image(file_bytes, "image/png", demo_mode=demo_mode)
    elif lower.endswith((".jpg", ".jpeg")):
        text = extract_text_from_image(file_bytes, "image/jpeg", demo_mode=demo_mode)
    else:
        text = "[Unsupported file format]"

    return {
        "filename": filename,
        "size_kb": round(len(file_bytes) / 1024, 1),
        "text": text,
    }


def combine_documents_text(documents: Dict[str, Dict[str, Any]]) -> str:
    """Formats session documents into a single labeled text block for AI agents."""
    sections = []
    for doc_type, info in documents.items():
        sections.append(
            f"=== DOCUMENT TYPE: {doc_type} | FILE: {info.get('filename', 'Unknown')} ===\n"
            f"{info.get('text', '')[:15000]}"
        )
    return "\n\n".join(sections)
