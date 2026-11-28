import re
import unicodedata
from app.core.logger import log

class TextCleaner:
    # Static method to clean raw text extracted from resumes
    @staticmethod
    def clean(raw_text: str) -> str:
        try:
            if raw_text is None or raw_text == "":
                return ""

            # fix weird characters and normalize unicode
            text = unicodedata.normalize("NFKD", raw_text)
            
            # keep only printable characters, newlines, and tabs
            clean_chars = []
            for char in text:
                if char.isprintable() or char == '\n' or char == '\t':
                    clean_chars.append(char)
            text = "".join(clean_chars)

            # split lines and remove extra spaces
            lines = text.split('\n')
            cleaned_lines = []
            
            # Process each line individually
            for line in lines:
                # Replace multiple spaces with a single space
                line = re.sub(' +', ' ', line)
                line = line.replace('\t', ' ')
                line = line.strip()
                
                # remove page numbers like "Page 1 of 2"
                if re.match(r'(?i)^page \d+ of \d+$', line):
                    continue
                    
                if line != "":
                    cleaned_lines.append(line)

            # Rejoin the cleaned lines into a single text block
            final_text = "\n".join(cleaned_lines)
            return final_text
        except Exception as e:
            log.error(f"Error in cleaning text: {e}", exc_info=True)
            return raw_text
