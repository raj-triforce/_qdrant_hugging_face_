import os
from app.document_loader.pdf_parser import chunk_text, extract_text_from_pdf
from app.db.qdrant_db import insert_data

def process_and_store_pdf(pdf_path:str):
    if not os.path.exists(pdf_path):
        print("Error file does not exist")

    full_text = extract_text_from_pdf(pdf_path)
    chunks = chunk_text(full_text, chunk_size=500, overlap=50)
    doc_name=os.path.basename(pdf_path)

    for i, chunk in enumerate(chunks):
        insert_data(chunk,doc_name)

if __name__ == "__main__":
    mypdf="data/Solicitation_zoo_event.pdf"
    process_and_store_pdf(mypdf)