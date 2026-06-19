from factories.pdf_factory import PDFFactory
from factories.excel_factory import ExcelFactory
from factories.word_factory import WordFactory


def main():

    choice = input(
        "Enter document type (pdf/excel/word): "
    ).lower()

    if choice == "pdf":
        factory = PDFFactory()

    elif choice == "excel":
        factory = ExcelFactory()

    elif choice == "word":
        factory = WordFactory()

    else:
        raise ValueError("Invalid document type")

    document = factory.create_document()

    document.generate()


if __name__ == "__main__":
    main()