import PyPDF2
from langchain_text_splitters import RecursiveCharacterTextSplitter


def extract_text_from_pdf(pdf_path: str):
    text = ''
    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
    return text


# def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
#     chunks = []
#     start = 0

#     while start < len(text):
#         end = start + chunk_size
#         chunk = text[start:end]
#         chunks.append(chunk)
#         start = end - overlap

#     return chunks

def chunk_text(text:str, chunk_size:int=500,overlap:int=50) -> list[str]:
    cleaned_text = text.replace(" \n", " ").replace("\n"," ")
    text_splitter = RecursiveCharacterTextSplitter(
        separators=["\n\n", "\n", ".", " ", ""],
        chunk_size=chunk_size,
        chunk_overlap=overlap,
        length_function=len,
    )
    chunks = text_splitter.split_text(cleaned_text)
    return chunks