from documents.document import Document


class PDFDocument(Document):

    def generate(self):
        print("Generating PDF Document")