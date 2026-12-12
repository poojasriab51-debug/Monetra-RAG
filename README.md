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




## Future Improvements

- Full-body 3D digital human with natural gestures.
- Multilingual financial conversations.
- Improved conversational memory.
- More financial document collections.
- Advanced document ranking and retrieval.
- Deployment with cloud hosting.
- Improved speech interaction and real-time voice conversations.



*Built with the goal of making financial knowledge more interactive through AI.*
### What Makes FinBot Different?

FinBot brings together three key capabilities:

- **Intelligent Document Retrieval:** Extracts information from financial PDFs, processes the content into searchable chunks, and retrieves relevant passages using semantic embeddings.
- **Context-Aware AI Conversations:** Uses Groq-powered LLM inference to generate natural-language responses based on retrieved financial information.
- **Interactive Voice Experience:** Converts responses into speech using Edge TTS and presents them through a realistic 3D animated avatar with synchronized lip movements.

### Key Capabilities

- Answers questions about banking, credit scores, deposit insurance, and income tax.
- Uses Retrieval-Augmented Generation to connect AI responses with financial reference documents.
- Performs semantic similarity search using Sentence Transformers.
- Provides conversational responses through a FastAPI backend.
- Supports text-to-speech and an animated talking-avatar interface.

### Knowledge Base & Reference Documents

FinBot uses a curated collection of financial reference documents as its knowledge base.

The following PDF documents were used:

1. **CREDIT SCORE CLARIFICATION.pdf** – Reference material about credit scores and related concepts.
2. **CREDIT SCORE RBI.pdf** – RBI-related credit score information.
3. **RBI.pdf** – Banking and regulatory reference material.
4. **DICGC Information Booklet** – Information about deposit insurance and depositor protection.
5. **Income Tax Tutorials – Income-tax Act, 2025** – Reference material covering income tax concepts and provisions.
6. **Income Tax Frequently Asked Questions – Income-tax Act, 2025** – Answers to common income tax-related questions.

These documents are processed, divided into smaller text chunks, and converted into embeddings to support semantic retrieval when users ask questions.

### Technology Behind FinBot

Python • React • Vite • FastAPI • Groq API • GPT-OSS-20B • Sentence Transformers • NumPy • PyPDF • Edge TTS

### How It Works

1. Financial PDF documents are loaded and processed.
2. The extracted text is divided into smaller chunks.
3. Sentence Transformers converts the chunks into numerical embeddings.
4. When a user asks a question, semantic similarity search retrieves relevant information.
5. The retrieved context is passed to the AI model through the Groq API.
6. The chatbot generates a context-aware response.
7. Edge TTS converts the response into speech, which is presented through the animated 3D avatar.

### The Vision

The goal of FinBot is to make financial knowledge less intimidating and easier to access. By combining document-grounded AI with voice interaction and a visual conversational interface, the project explores how AI can create a more approachable way for people to understand financial information.

**FinBot is an exploration of the intersection of Generative AI, Retrieval-Augmented Generation, and human-computer interaction.**<img width="1162" height="675" alt="95ED8C27-0153-44D5-B53E-E1B805A80A5D_1_105_c" src="https://github.com/user-attachments/assets/f27b7305-7a9f-48f2-ae7b-08188cd0cbed" /> 

## Disclaimer

FinBot is an educational project intended to provide general financial information. It is not a substitute for professional financial, legal, tax, or investment advice.

Responses depend on the information available in the uploaded documents and the language model.

## Author

** Poojasri AB **

