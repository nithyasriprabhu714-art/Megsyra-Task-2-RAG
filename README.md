# Task 2 – RAG Knowledge Assistant

## Overview
A Retrieval-Augmented Generation (RAG) application built using Python and the Gemini API. It reads PDF documents, retrieves relevant information, and generates answers based on the document content.

## Features
- PDF text extraction using PyPDF.
- Text chunking.
- Keyword-based document retrieval.
- Gemini AI-powered question answering.
- Answers grounded in the provided document context.

## Technologies Used
- Python
- Google Gemini API
- Google GenAI SDK
- PyPDF
- Python-dotenv

## How to Run
1. Install dependencies:
   `python -m pip install -r requirements.txt`
2. Configure `GEMINI_API_KEY` in the main project's `.env` file.
3. Add PDF files to the `documents` folder.
4. Run:
   `python rag_assistant.py`

## Example
Question: What tasks were completed in the operations report?

Answer:
1. Document verification completed.
2. Customer records updated.
3. Monthly report prepared.

## Project Structure
- `rag_assistant.py` – Main application.
- `documents/` – PDF documents.
- `screenshots/` – Application output screenshot.
- `requirements.txt` – Dependencies.