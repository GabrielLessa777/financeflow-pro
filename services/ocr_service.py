import pdfplumber
import pytesseract
from PIL import Image
import re

class OCRService:
    @staticmethod
    def process_pdf(uploaded_file):
        """Extrai texto de PDFs digitais."""
        try:
            with pdfplumber.open(uploaded_file) as pdf:
                text = ""
                for page in pdf.pages:
                    text += page.extract_text() or ""
            return OCRService._parse_boleto_text(text)
        except Exception as e:
            return {"valor": "0,00", "texto_bruto": f"Erro: {str(e)}"}

    @staticmethod
    def process_image(image_file):
        """Extrai texto de imagens usando OCR."""
        try:
            img = Image.open(image_file)
            text = pytesseract.image_to_string(img)
            return OCRService._parse_boleto_text(text)
        except Exception as e:
            return {"valor": "0,00", "texto_bruto": f"Erro: {str(e)}"}

    @staticmethod
    def _parse_boleto_text(text):
        """Tenta encontrar valores financeiros no texto."""
        # Procura por R$ ou valores com vírgula (ex: 1.250,00)
        valor_match = re.search(r"(?:R\$|)\s?(\d{1,3}(?:\.\d{3})*,\d{2})", text)
        valor = valor_match.group(1) if valor_match else "0,00"
        return {"valor": valor, "texto_bruto": text[:500]}