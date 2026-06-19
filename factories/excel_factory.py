from factories.document_factory import DocumentFactory
from documents.excel_document import ExcelDocument


class ExcelFactory(DocumentFactory):

    def create_document(self):
        return ExcelDocument()