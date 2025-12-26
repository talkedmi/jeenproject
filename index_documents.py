# This is a sample Python script.
from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
POSTGRES_URL = os.getenv("POSTGRES_URL")

# extracts text from PDF
import pdfplumber

def extract_text_from_pdf(path):
    text = ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text


# extracts text from doc

from docx import Document

def extract_text_from_docx(path):
    doc = Document(path)
    return "\n".join(p.text for p in doc.paragraphs)


# choose whether doc or pdf

def extract_text(path):
    if path.endswith(".pdf"):
        return extract_text_from_pdf(path)
    elif path.endswith(".docx"):
        return extract_text_from_docx(path)
    else:
        raise ValueError("Unsupported file type")

# text cut to chunks

def split_fixed(text, size=500, overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        start += size - overlap
    return chunks



#split by paragraph

def split_by_paragraph(text):
    return [p for p in text.split("\n\n") if p.strip()]

#embedding creation with gemini
from google import genai

client = genai.Client(api_key=GEMINI_API_KEY)

def create_embedding(text: str):
    text = text[:2000]
    resp = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text,
    )
    return resp.embeddings[0].values





# save to postgreSQL table

import psycopg2

def save_chunk(chunk, embedding, filename, strategy):


    conn = psycopg2.connect(POSTGRES_URL)
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO document_vectors
        (chunk_text, embedding, filename, split_strategy)
        VALUES (%s, %s, %s, %s)
    """, (chunk, embedding, filename, strategy))

    conn.commit()
    cur.close()
    conn.close()

# main program

def main(file_path, strategy):
    text = extract_text(file_path)

    if strategy == "fixed":
        chunks = split_fixed(text)

    elif strategy == "paragraph":
        chunks = split_by_paragraph(text)
    else:
        raise ValueError("Invalid split strategy")

    for chunk in chunks:
        if not chunk.strip():
            continue
        embedding = create_embedding(chunk[:2000])
        save_chunk(chunk, embedding, file_path, strategy)


if __name__ == "__main__":
    main("data/documents/Tal_Kedmi_CV.pdf", "fixed")

