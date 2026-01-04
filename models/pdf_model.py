class PDFDocument:
    def __init__(self, pages: list[str]):
        self.original_pages = pages
        self.pages = pages.copy()

    def update_page(self, index: int, content: str):
        self.pages[index] = content

    def to_markdown(self) -> str:
        md = []
        for i, page in enumerate(self.pages, start=1):
            md.append(f"## Página {i}\n\n{page}\n")
        return "\n".join(md)
