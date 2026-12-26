
import fitz
from docx import Document
from pptx import Presentation
from pathlib import Path


def load_document(file_path):

    file_path = Path(file_path)
    extension = file_path.suffix.lower()
    text = ""

    # PDF
    if extension == ".pdf":
        doc = fitz.open(file_path)
        text = "\n".join(page.get_text() for page in doc)
        doc.close()

    # DOCX
    elif extension == ".docx":
        doc = Document(file_path)
        text = "\n".join(
            paragraph.text for paragraph in doc.paragraphs
        )

    # PPTX
    elif extension == ".pptx":
        presentation = Presentation(file_path)

        text = "\n".join(
            shape.text
            for slide in presentation.slides
            for shape in slide.shapes
            if shape.has_text_frame
        )

    # TXT
    elif extension == ".txt":
        text = file_path.read_text(encoding="utf-8")

    else:
        raise ValueError(f"Unsupported file format: {extension}")

    return text


def load_folder(folder_path):

    documents = []

    folder_path = Path(folder_path)

    for file_path in folder_path.rglob("*"):

        if file_path.is_file():

            try:
                text = load_document(file_path)

                if text.strip():
                    documents.append({
                        "text": text,
                        "source": str(file_path)
                    })

            except Exception as e:
                print(f"Error loading {file_path}: {e}")

    return documents
