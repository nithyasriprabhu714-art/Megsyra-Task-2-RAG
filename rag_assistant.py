
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from pypdf import PdfReader

# Load API key from main project folder
PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in main project .env")

client = genai.Client(api_key=api_key)

DOCUMENTS_DIR = Path(__file__).parent / "documents"


def extract_pdf_text():
    text = ""

    for pdf_file in DOCUMENTS_DIR.glob("*.pdf"):
        reader = PdfReader(str(pdf_file))

        for page in reader.pages:
            text += page.extract_text() or ""

    return text


def split_into_chunks(text, chunk_size=1500):
    return [
        text[i:i + chunk_size]
        for i in range(0, len(text), chunk_size)
    ]


def retrieve_chunks(question, chunks, top_k=3):
    question_words = set(question.lower().split())

    scored_chunks = []

    for chunk in chunks:
        chunk_words = set(chunk.lower().split())
        score = len(question_words & chunk_words)

        if score > 0:
            scored_chunks.append((score, chunk))

    scored_chunks.sort(reverse=True, key=lambda item: item[0])

    return [chunk for score, chunk in scored_chunks[:top_k]]


def ask_question(question, chunks):
    relevant_chunks = retrieve_chunks(question, chunks)

    if not relevant_chunks:
        return "No relevant information found in the documents."

    context = "\n\n".join(relevant_chunks)

    prompt = f"""
    Answer the question using ONLY the provided document context.
    If the answer is not present, say that the documents do not contain it.

    Document Context:
    {context}

    Question:
    {question}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


def main():
    print("=" * 50)
    print("       RAG KNOWLEDGE ASSISTANT")
    print("=" * 50)

    text = extract_pdf_text()

    if not text.strip():
        print("No PDF documents found. Add a PDF to the documents folder.")
        return

    chunks = split_into_chunks(text)

    print(f"\nLoaded {len(chunks)} document chunks.")

    while True:
        question = input("\nAsk a question (or type exit): ").strip()

        if question.lower() == "exit":
            break

        if question:
            try:
                print("\nAI ANSWER:\n")
                print(ask_question(question, chunks))
            except Exception as error:
                print("Error:", error)


if __name__ == "__main__":
    main()
