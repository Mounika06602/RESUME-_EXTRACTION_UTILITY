import fitz  # PyMuPDF
import docx
import io
import os
import tempfile
from bs4 import BeautifulSoup
from striprtf.striprtf import rtf_to_text
from odf.opendocument import load
from odf.text import P
from odf import teletype

def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extracts text from a PDF file."""
    text = ""
    try:
        pdf_document = fitz.open(stream=file_bytes, filetype="pdf")
        for page_num in range(pdf_document.page_count):
            page = pdf_document.load_page(page_num)
            text += page.get_text("text") + "\n"
        pdf_document.close()
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
    return text.strip()

def extract_text_from_docx(file_bytes: bytes) -> str:
    """Extracts text from a DOCX file."""
    text = ""
    try:
        document = docx.Document(io.BytesIO(file_bytes))
        for para in document.paragraphs:
            text += para.text + "\n"
    except Exception as e:
        print(f"Error extracting text from DOCX: {e}")
    return text.strip()

def extract_text_from_txt(file_bytes: bytes) -> str:
    """Extracts text from a plain text file (.txt, .md, .json)."""
    try:
        return file_bytes.decode('utf-8', errors='ignore').strip()
    except Exception as e:
        print(f"Error extracting text from TXT: {e}")
        return ""

def extract_text_from_xml(file_bytes: bytes) -> str:
    """Extracts text from an XML file."""
    try:
        soup = BeautifulSoup(file_bytes, 'xml')
        return soup.get_text(separator=' ', strip=True)
    except Exception as e:
        print(f"Error extracting text from XML: {e}")
        return ""

def extract_text_from_rtf(file_bytes: bytes) -> str:
    """Extracts text from an RTF file."""
    try:
        text = file_bytes.decode('utf-8', errors='ignore')
        return rtf_to_text(text).strip()
    except Exception as e:
        print(f"Error extracting text from RTF: {e}")
        return ""

def extract_text_from_odt(file_bytes: bytes) -> str:
    """Extracts text from an ODT file."""
    try:
        doc = load(io.BytesIO(file_bytes))
        text_elements = doc.getElementsByType(P)
        text = "\n".join([teletype.extractText(element) for element in text_elements])
        return text.strip()
    except Exception as e:
        print(f"Error extracting text from ODT: {e}")
        return ""

def extract_text_from_doc(file_bytes: bytes) -> str:
    """Extracts text from a legacy .doc file using MS Word COM automation."""
    text = ""
    path = None
    try:
        import win32com.client
        import pythoncom
        pythoncom.CoInitialize()
        
        fd, path = tempfile.mkstemp(suffix=".doc")
        with os.fdopen(fd, 'wb') as f:
            f.write(file_bytes)
            
        word = win32com.client.Dispatch("Word.Application")
        word.Visible = False
        doc = word.Documents.Open(path)
        text = doc.Content.Text
        doc.Close(False)
        word.Quit()
        
    except Exception as e:
        print(f"Error extracting text from legacy DOC: {e}")
    finally:
        try:
            import pythoncom
            pythoncom.CoUninitialize()
        except:
            pass
        if path and os.path.exists(path):
            try:
                os.remove(path)
            except:
                pass
            
    return text.strip()
