import fitz
import pytesseract
from PIL import Image
import whisper

def extract_pdf(file):
    doc = fitz.open(file)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def extract_image(file):
    return pytesseract.image_to_string(Image.open(file))

def extract_audio(file):
    model = whisper.load_model("base")
    result = model.transcribe(file)
    return result["text"]

def extract_text(file_path):
    if file_path.endswith(".pdf"):
        return extract_pdf(file_path)
    elif file_path.endswith(".png") or file_path.endswith(".jpg"):
        return extract_image(file_path)
    elif file_path.endswith(".mp3") or file_path.endswith(".wav"):
        return extract_audio(file_path)
    else:
        return "Unsupported file type"