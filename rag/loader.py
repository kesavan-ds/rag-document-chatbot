
import pymupdf
from docx import Document
from pptx import Presentation
from pathlib import Path


def table_to_text(table):

    rows = []

    for row in table.rows:
        cells = [cell.text.strip() for cell in row.cells]
        rows.append(" | ".join(cells))

    # End with a full stop so the chunker can split after a table
    return "\n".join(rows) + "."


def load_document(file_path):

    file_path = Path(file_path)
    extension = file_path.suffix.lower()

    # PDF
    if extension == ".pdf":
        with pymupdf.open(file_path) as doc:
            return "\n".join(page.get_text() for page in doc)

    # DOCX
    if extension == ".docx":
        doc = Document(file_path)

        parts = [paragraph.text for paragraph in doc.paragraphs]
        parts += [table_to_text(table) for table in doc.tables]

        return "\n".join(parts)

    # PPTX
    if extension == ".pptx":
        presentation = Presentation(file_path)
        parts = []

        for slide in presentation.slides:
            for shape in slide.shapes:

                if shape.has_text_frame:
                    parts.append(shape.text_frame.text)

                elif shape.has_table:
                    parts.append(table_to_text(shape.table))

        return "\n".join(parts)

    # TXT
    if extension == ".txt":
        return file_path.read_text(encoding="utf-8", errors="replace")

    raise ValueError(f"Unsupported file format: {extension}")


def load_folder(folder_path):

    documents = []

    for file_path in Path(folder_path).rglob("*"):

        if not file_path.is_file():
            continue

        try:
            text = load_document(file_path)

            if text.strip():
                documents.append({
                    "text": text,
                    "source": str(file_path)
                })

            else:
                print(f"No text found in {file_path} (it may be scanned).")

        except Exception as e:
            print(f"Error loading {file_path}: {e}")

    return documents