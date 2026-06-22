from pathlib import Path
from docling.document_converter import DocumentConverter
from hierarchical.postprocessor import ResultPostprocessor

class DoclingAdapter:

    def __init__(self):
        self.converter = DocumentConverter()

    def parse(self, file_path: str):
        result = self.converter.convert(file_path)

        suffix = Path(file_path).suffix.lower()

        if suffix == ".pdf":
            ResultPostprocessor(result).process()

        return result.document
