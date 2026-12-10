
import re
import os
from pathlib import Path
import tempfile

import edge_tts
import numpy as np

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, StreamingResponse
from starlette.background import BackgroundTask
from pydantic import BaseModel
from groq import Groq
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer


# -----------------------------
# CONFIGURATION
# -----------------------------

load_dotenv()

GROQ_MODEL = "openai/gpt-oss-20b"
PDF_FOLDER = Path("documents")
TTS_VOICE = "en-IN-NeerjaNeural"

app = FastAPI(title="FinBot RAG API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

print("Loading embedding model...")

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

documents = []
all_chunks = []
embeddings = None


# -----------------------------
# CLEAN TEXT FOR SPEECH
# -----------------------------

def clean_text_for_speech(text):

    # Remove code blocks
    text = re.sub(
        r"```.*?```",
        " ",
        text,
        flags=re.DOTALL
    )

    # Remove inline code formatting
    text = re.sub(r"`([^`]*)`", r"\1", text)

    # Convert Markdown links into readable text
    text = re.sub(
        r"\[([^\]]+)\]\([^)]+\)",
        r"\1",
        text
    )

    # Remove Markdown images
    text = re.sub(
        r"!\[([^\]]*)\]\([^)]+\)",
        r"\1",
        text
    )

    # Remove headings
    text = re.sub(
        r"^\s{0,3}#{1,6}\s*",
        "",
        text,
        flags=re.MULTILINE
    )

    # Remove blockquote symbols
    text = re.sub(
        r"^\s*>\s?",
        "",
        text,
        flags=re.MULTILINE
    )

    cleaned_lines = []

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        # Remove Markdown table separator rows
        if re.fullmatch(r"[\s|:\-]+", line):
            continue

        # Convert table rows into spoken phrases
        if "|" in line:

            cells = [
                cell.strip()
                for cell in line.strip("|").split("|")
            ]

            line = ", ".join(
                cell for cell in cells if cell
            )

        # Remove bullet points
        line = re.sub(
            r"^\s*[-*+]\s+",
            "",
            line
        )

        # Remove numbered list markers
        line = re.sub(
            r"^\s*\d+[.)]\s+",
            "",
            line
        )

        cleaned_lines.append(line)

    text = " ".join(cleaned_lines)

    # Remove bold and italic formatting
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"__(.*?)__", r"\1", text)

    text = re.sub(
        r"(?<!\w)\*(.*?)\*(?!\w)",
        r"\1",
        text
    )

    text = re.sub(
        r"(?<!\w)_(.*?)_(?!\w)",
        r"\1",
        text
    )

    # Remove remaining Markdown symbols
    text = re.sub(r"[*_#|`]", " ", text)

    # Normalize spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# -----------------------------
# READ PDF FILES
# -----------------------------

def load_pdfs():

    global documents

    documents = []

    PDF_FOLDER.mkdir(exist_ok=True)

    pdf_files = list(PDF_FOLDER.glob("*.pdf"))

    if not pdf_files:

        raise RuntimeError(
            "No PDF files found. Add your financial PDFs "
            "to the documents folder."
        )

    for pdf_path in pdf_files:

        reader = PdfReader(str(pdf_path))

        for page_number, page in enumerate(
            reader.pages,
            start=1
        ):

            page_text = page.extract_text() or ""

            if page_text.strip():

                documents.append({
                    "text": page_text,
                    "source": pdf_path.name,
                    "page": page_number
                })

    print(f"Loaded {len(documents)} PDF pages.")


# -----------------------------
# SPLIT TEXT INTO CHUNKS
# -----------------------------

def create_chunks(chunk_size=1000, overlap=150):

    global all_chunks

    all_chunks = []

    for document in documents:

        text = document["text"]

        start = 0
        chunk_id = 0

        while start < len(text):

            end = start + chunk_size
            chunk_text = text[start:end]

            if chunk_text.strip():

                all_chunks.append({
                    "text": chunk_text,
                    "source": document["source"],
                    "page": document["page"],
                    "chunk_id": chunk_id
                })

            chunk_id += 1
            start += chunk_size - overlap

    print(f"Created {len(all_chunks)} text chunks.")


# -----------------------------
# CREATE EMBEDDINGS
# -----------------------------

def create_embeddings():

    global embeddings

    texts = [
        chunk["text"]
        for chunk in all_chunks
    ]

    embeddings = embedding_model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    print("Embeddings created:", embeddings.shape)


# -----------------------------
# RETRIEVE RELEVANT DOCUMENTS
# -----------------------------

def retrieve_documents(query, top_k=3):

    query_embedding = embedding_model.encode(
        [query],
        normalize_embeddings=True
    )[0]

    similarities = np.dot(
        embeddings,
        query_embedding
    )

    top_indices = np.argsort(similarities)[::-1][:top_k]

    results = []

    for index in top_indices:

        chunk = all_chunks[index]

        results.append({
            **chunk,
            "similarity": float(similarities[index])
        })

    return results


# -----------------------------
# GENERATE ANSWER USING GROQ
# -----------------------------

def rag_chatbot(question):

    retrieved_docs = retrieve_documents(question)

    context = ""

    for doc in retrieved_docs:

        context += (
            f"\nSource: {doc['source']}, "
            f"Page: {doc['page']}\n"
            f"{doc['text']}\n"
        )

    prompt = f"""
Answer the user's question using the provided financial documents.

If the answer is not available in the documents, clearly say
that the documents do not contain enough information.

Do not invent financial facts.

Write in clear, natural language suitable for speaking aloud.
Avoid Markdown tables, decorative symbols, and unnecessary
formatting. Use simple headings and numbered points only
when they improve readability.

Financial document context:
{context}

User question:
{question}
"""

    response = groq_client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are FinBot, a helpful financial "
                    "education assistant."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    answer = response.choices[0].message.content

    sources = [
        {
            "source": doc["source"],
            "page": doc["page"]
        }
        for doc in retrieved_docs
    ]

    return {
        "answer": answer,
        "sources": sources
    }


# -----------------------------
# API REQUEST FORMATS
# -----------------------------

class ChatRequest(BaseModel):
    question: str


class TTSRequest(BaseModel):
    text: str


# -----------------------------
# STARTUP
# -----------------------------

@app.on_event("startup")
def startup_event():

    if not os.getenv("GROQ_API_KEY"):

        raise RuntimeError(
            "GROQ_API_KEY is missing from your .env file."
        )

    load_pdfs()
    create_chunks()
    create_embeddings()

    print("FinBot RAG backend is ready!")


# -----------------------------
# HOME API
# -----------------------------

@app.get("/")
def home():

    return {
        "message": "FinBot API is running."
    }


# -----------------------------
# CHAT API
# -----------------------------

@app.post("/chat")
def chat(request: ChatRequest):

    question = request.question.strip()

    if not question:

        raise HTTPException(
            status_code=400,
            detail="Please enter a question."
        )

    try:

        return rag_chatbot(question)

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# -----------------------------
# ORIGINAL TEXT-TO-SPEECH API
# -----------------------------

@app.post("/tts")
async def generate_speech(request: TTSRequest):

    text = clean_text_for_speech(
        request.text.strip()
    )

    if not text:

        raise HTTPException(
            status_code=400,
            detail="Text cannot be empty."
        )

    audio_path = None

    try:

        with tempfile.NamedTemporaryFile(
            suffix=".mp3",
            delete=False
        ) as temp_file:

            audio_path = temp_file.name

        communicate = edge_tts.Communicate(
            text,
            TTS_VOICE
        )

        await communicate.save(audio_path)

        return FileResponse(
            audio_path,
            media_type="audio/mpeg",
            filename="finbot.mp3",
            background=BackgroundTask(
                os.unlink,
                audio_path
            )
        )

    except Exception as error:

        if audio_path and os.path.exists(audio_path):
            os.unlink(audio_path)

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# -----------------------------
# STREAMING TEXT-TO-SPEECH API
# -----------------------------

@app.get("/tts-stream")
async def stream_speech(text: str):

    text = clean_text_for_speech(text)

    if not text:

        raise HTTPException(
            status_code=400,
            detail="Text cannot be empty."
        )

    async def audio_generator():

        communicate = edge_tts.Communicate(
            text,
            TTS_VOICE
        )

        async for chunk in communicate.stream():

            if chunk["type"] == "audio":

                yield chunk["data"]

    return StreamingResponse(
        audio_generator(),
        media_type="audio/mpeg",
        headers={
            "Cache-Control": "no-cache",
            "Content-Disposition": (
                "inline; filename=finbot.mp3"
            )
        }
    )
