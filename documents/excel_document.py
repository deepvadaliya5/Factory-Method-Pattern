from documents.document import Document


class ExcelDocument(Document):

    def generate(self):
        print("Generating Excel Document")