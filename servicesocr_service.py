import pdfplumber
import pytesseract
from PIL import Image
import re

class OCRService:
    @staticmethod
    def process_pdf(file_path):
        """Extrai texto de PDFs digitais."""
        with pdfplumber.open(file_path) as pdf:
            text = ""
            for page in pdf.pages:
                text += page.extract_text()
        return OCRService._parse_boleto_text(text)

    @staticmethod
    def process_image(image_file):
        """Extrai texto de fotos usando Tesseract OCR."""
        img = Image.open(image_file)
        text = pytesseract.image_to_string(img)
        return OCRService._parse_boleto_text(text)

    @staticmethod
    def _parse_boleto_text(text):
        """Busca padrões de valores e datas no texto extraído."""
        # Busca padrão de valor (ex: 1.250,00 ou 1250.00)
        valor_match = re.search(r"R\$\s?(\d+[\.,]\d{2})", text)
        valor = valor_match.group(1) if valor_match else "0.00"
        
        # Busca linha digitável (padrão de 47-48 dígitos)
        linha_match = re.search(r"\d{5}\.\d{5}\s\d{5}\.\d{6}\s\d{5}\.\d{6}\s\d\s\d{14}", text)
        linha = linha_match.group(0) if linha_match else "Linha não detectada"
        
        return {
            "valor": valor,
            "linha_digitavel": linha,
            "texto_bruto": text[:200] # Para debug
        }