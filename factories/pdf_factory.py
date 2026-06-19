from factories.document_factory import DocumentFactory
from documents.pdf_document import PDFDocument


class PDFFactory(DocumentFactory):

    def create_document(self):
        return PDFDocument()