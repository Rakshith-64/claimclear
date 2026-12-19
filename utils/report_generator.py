import io
import pandas as pd
from fpdf import FPDF
from config import DISCLAIMER_TEXT


def _sanitize_latin1(text: str) -> str:
    """Replaces characters outside Latin-1 so built-in FPDF fonts never crash."""
    replacements = {
        "\u2013": "-",
        "\u2014": "--",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2022": "*",
        "\u20b9": "INR ",
    }
    for k, v in replacements.items():
        text = text.replace(k, v)
    return text.encode("latin-1", "replace").decode("latin-1")


def generate_appeal_pdf(letter_text: str, claim_ref: str) -> bytes:
    """Generates a clean downloadable PDF for the edited appeal letter."""
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.add_page()

    pdf.set_font("Helvetica", "B", 15)
    pdf.set_text_color(30, 64, 175)
    pdf.cell(0, 10, _sanitize_latin1("Health Insurance Claim Appeal Letter"), new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(100, 116, 139)
    pdf.cell(0, 6, _sanitize_latin1(f"Prepared via ClaimClear | Claim Ref: {claim_ref}"), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(30, 41, 59)
    for line in letter_text.splitlines():
        if not line.strip():
            pdf.ln(4)
        else:
            pdf.multi_cell(0, 6, _sanitize_latin1(line))

    pdf.ln(8)
    pdf.set_draw_color(203, 213, 225)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(3)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(100, 116, 139)
    pdf.multi_cell(0, 4.5, _sanitize_latin1(DISCLAIMER_TEXT))

    return bytes(pdf.output())


def generate_checklist_csv(items: list) -> bytes:
    """Converts document checklist items to downloadable CSV bytes."""
    df = pd.DataFrame(items)
    buffer = io.StringIO()
    df.to_csv(buffer, index=False)
    return buffer.getvalue().encode("utf-8")
