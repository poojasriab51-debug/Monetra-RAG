# FinBot – Your AI-Powered Financial Companion

**Making financial knowledge easier to understand, one conversation at a time.**

FinBot is an AI-powered financial assistant designed to make financial information more accessible, understandable, and interactive. It combines Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and voice-based interaction to help users explore financial topics through natural conversations.

Unlike a conventional chatbot that relies only on general AI knowledge, FinBot retrieves relevant information from a curated collection of financial documents before generating responses. This helps provide answers that are more relevant to the user's questions and grounded in available reference material.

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
