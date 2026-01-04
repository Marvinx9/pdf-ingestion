from services.pdf_extractor import PDFExtractorService
from services.translator import GeminiTranslatorService
from models.pdf_model import PDFDocument
from pathlib import Path

class PDFController:
    def __init__(self):
        self.document: PDFDocument | None = None
        self.translator = GeminiTranslatorService()

    def load_pdf(self, pdf_path: str):
        pages = PDFExtractorService.extract_pages(pdf_path)

        translated_pages = [
            self.translator.translate_to_pt_br(page)
            for page in pages
        ]

        self.document = PDFDocument(translated_pages)

    def update_page(self, index: int, content: str):
        self.document.update_page(index, content)

    def save_markdown(self, output_path="output.md"):
        md_content = self.document.to_markdown()
        Path(output_path).write_text(md_content, encoding="utf-8")
