from app.utils.extractors import TextExtractor

def test_extract():
    # test pdf
    try:
        data = b"wrong pdf data"
        result = TextExtractor.extract_from_pdf(data)
        print("PDF test failed - it should have crashed")
    except Exception as e:
        print("PDF test pass, caught error:", e)

    # test docx
    try:
        data = b"wrong docx data"
        result = TextExtractor.extract_from_docx(data)
        print("DOCX test failed")
    except Exception as e:
        print("DOCX test pass")

    # test legacy doc
    try:
        data = b"wrong legacy doc data"
        result = TextExtractor.extract_from_doc(data)
        print("DOC test failed")
    except Exception as e:
        print("DOC test pass")

test_extract()
