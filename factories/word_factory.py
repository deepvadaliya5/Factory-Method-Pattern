from factories.document_factory import DocumentFactory
from documents.word_document import WordDocument


class WordFactory(DocumentFactory):

    def create_document(self):
        return WordDocument()