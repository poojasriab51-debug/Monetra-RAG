
# FinBot – AI-Powered Financial Knowledge Assistant

An intelligent financial education chatbot that combines **Retrieval-Augmented Generation (RAG), Large Language Models (LLMs), Text-to-Speech (TTS), and a 3D talking avatar** to make financial knowledge more accessible and interactive.

FinBot answers financial questions using information retrieved from uploaded PDF documents and delivers responses through a conversational AI interface with voice and lip-sync.

## Overview

FinBot is designed to help users understand financial concepts such as credit scores, banking, loans, deposit insurance, and income tax.

Unlike a traditional chatbot, FinBot uses document-based retrieval to ground its responses in a collection of financial PDFs. It also integrates speech generation and an animated digital human to create a more engaging conversational experience.

## Features

- **Retrieval-Augmented Generation (RAG):** Retrieves relevant information from financial PDF documents before generating answers.
- **Semantic Search:** Uses Sentence Transformers to convert text into numerical embeddings and identify relevant document chunks.
- **AI-Powered Responses:** Generates natural-language responses using the Groq API.
- **PDF Knowledge Base:** Extracts and processes information from uploaded financial documents.
- **Voice Generation:** Converts chatbot responses into speech using Microsoft Edge TTS.
- **3D Talking Avatar:** Features an animated female digital human with blinking and audio-driven lip-sync.
- **Source References:** Displays the source PDF filenames and page numbers associated with retrieved information.
- **Interactive Web Interface:** Built using React and Vite.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js, Vite |
| Backend | Python, FastAPI |
| AI / LLM | Groq API |
| LLM Model | openai/gpt-oss-20b |
| Embeddings | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Similarity | NumPy Cosine Similarity |
| PDF Processing | PyPDF |
| Text-to-Speech | Microsoft Edge TTS |
| Avatar | Talking Avatar, Three.js |
| API Communication | REST API |

<img width="1162" height="675" alt="95ED8C27-0153-44D5-B53E-E1B805A80A5D_1_105_c" src="https://github.com/user-attachments/assets/e0e15fab-6dd9-452f-8bc3-6e1ef7302495" />


## How It Works

### 1. PDF Processing
Financial PDF documents are uploaded to the knowledge base. PyPDF extracts text from each page.

### 2. Text Chunking
The extracted text is divided into smaller chunks to make document retrieval more efficient.

- Chunk size: 1000 characters
- Chunk overlap: 150 characters

### 3. Embedding Generation
The `all-MiniLM-L6-v2` Sentence Transformer model converts document chunks into 384-dimensional embeddings.

### 4. Semantic Retrieval
When a user submits a question, FinBot generates a query embedding and calculates cosine similarity using NumPy to retrieve the three most relevant document chunks.

### 5. Response Generation
The retrieved information is passed as context to the Groq-hosted language model, which generates a response grounded in the available documents.

### 6. Voice Generation
The generated response is converted into speech using Microsoft Edge TTS with the `en-IN-NeerjaNeural` voice.

### 7. Avatar Animation
The generated audio is passed to the 3D talking avatar, which plays the audio and synchronizes its mouth movements.

### Knowledge Base & Reference Documents

## FinBot uses a curated collection of financial reference documents as its knowledge base.

The following PDF documents were used:

1.CREDIT SCORE CLARIFICATION.pdf – Reference material about credit scores and related concepts.
2.CREDIT SCORE RBI.pdf – RBI-related credit score information.
3.RBI.pdf – Banking and regulatory reference material.
4.DICGC Information Booklet – Information about deposit insurance and depositor protection.

5.Income Tax Tutorials – Income-tax Act, 2025 – Reference material covering income tax concepts and provisions.


These documents are processed, divided into smaller text chunks, and converted into embeddings to support semantic retrieval when users ask questions.





## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Node.js and npm
- Groq API key
- Git


## Future Improvements

- Full-body 3D digital human with natural gestures.
- Multilingual financial conversations.
- Improved conversational memory.
- More financial document collections.
- Advanced document ranking and retrieval.
- Deployment with cloud hosting.
- Improved speech interaction and real-time voice conversations.

## Disclaimer

FinBot is an educational project intended to provide general financial information. It is not a substitute for professional financial, legal, tax, or investment advice.

Responses depend on the information available in the uploaded documents and the language model.

## Author

**Poojasri**

Electronics and Communication Engineering Student  
Interested in Artificial Intelligence, Machine Learning, and building practical AI applications.

---

*Built with the goal of making financial knowledge more interactive through AI.*
