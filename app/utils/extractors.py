import fitz  # PyMuPDF
import docx
import io
import os
import tempfile
from app.core.logger import log

class TextExtractor:
    # Method to extract raw text from PDF files using PyMuPDF (fitz)
    @staticmethod
    def extract_from_pdf(file_bytes: bytes) -> str:
        text = ""
        try:
            pdf_document = fitz.open(stream=file_bytes, filetype="pdf")
            for page_num in range(pdf_document.page_count):
                page = pdf_document.load_page(page_num)
                # Retrieve text blocks to maintain document structure
                blocks = page.get_text("blocks")
                for block in blocks:
                    if len(block) >= 5:
                        text = text + block[4] + "\n"
            pdf_document.close()
            return text
        except Exception as e:
            log.error(f"Error in pdf extraction: {e}", exc_info=True)
            raise Exception("Failed to read PDF")

    # Method to extract raw text from modern Word documents (.docx) using python-docx
    @staticmethod
    def extract_from_docx(file_bytes: bytes) -> str:
        text = ""
        try:
            document = docx.Document(io.BytesIO(file_bytes))
            for para in document.paragraphs:
                text = text + para.text + "\n"
            return text
        except Exception as e:
            log.error(f"Error in docx extraction: {e}", exc_info=True)
            raise Exception("Failed to read DOCX")

    # Method to extract text from legacy Word documents (.doc) using COM automation on Windows
    @staticmethod
    def extract_from_doc(file_bytes: bytes) -> str:
        text = ""
        path = None
        try:
            import win32com.client
            import pythoncom

            pythoncom.CoInitialize()

            fd, path = tempfile.mkstemp(suffix=".doc")
            with os.fdopen(fd, "wb") as f:
                f.write(file_bytes)

            # Initialize Word Application via COM automation
            word = win32com.client.Dispatch("Word.Application")
            word.Visible = False
            doc = word.Documents.Open(path)
            text = doc.Content.Text
            doc.Close(False)
            word.Quit()
            return text

        except Exception as e:
            log.error(f"Error in doc extraction: {e}", exc_info=True)
            raise Exception("Failed to read legacy DOC")
            
        finally:
            try:
                import pythoncom
                pythoncom.CoUninitialize()
            except:
                pass
                
            if path is not None and os.path.exists(path):
                try:
                    os.remove(path)
                except:
                    pass
