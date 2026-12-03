"""PDF text extraction for SyllabusFlow AI."""
import io


def extract_text(uploaded_file) -> str:
    """Extract plain text from a Streamlit UploadedFile PDF object.

    Tries PyPDF2 first, falls back to pdfplumber.  Returns empty string on
    failure rather than raising so callers can degrade gracefully.
    """
    try:
        raw_bytes = uploaded_file.read()

        # --- Attempt 1: PyPDF2 ---
        try:
            from PyPDF2 import PdfReader  # type: ignore

            reader = PdfReader(io.BytesIO(raw_bytes))
            text = "\n".join(page.extract_text() or "" for page in reader.pages)
            if text.strip():
                return text
        except ImportError:
            pass
        except Exception:
            pass

        # --- Attempt 2: pdfplumber ---
        try:
            import pdfplumber  # type: ignore

            with pdfplumber.open(io.BytesIO(raw_bytes)) as pdf:
                text = "\n".join(p.extract_text() or "" for p in pdf.pages)
            if text.strip():
                return text
        except ImportError:
            pass
        except Exception:
            pass

        return ""

    except Exception:
        return ""
