# FinBot – AI-Powered Financial Assistant

FinBot is an AI-powered financial chatbot that helps users understand financial topics through simple, conversational interactions. It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from financial documents and generate context-aware answers.

The project combines document-based question answering, AI-generated responses, text-to-speech, and a 3D talking avatar to create an interactive financial assistance experience.

## Features

- **Document-Based Question Answering:** Retrieves relevant information from uploaded financial PDF documents.
- **Retrieval-Augmented Generation (RAG):** Uses semantic search to provide answers grounded in the available documents.
- **AI-Powered Responses:** Uses Groq API with the `openai/gpt-oss-20b` model to generate responses.
- **Text-to-Speech:** Converts chatbot responses into speech using Edge TTS.
- **3D Talking Avatar:** Includes a realistic animated avatar with speech and lip synchronization.
- **Voice Interaction:** Provides an audio-based way to interact with the chatbot.
- **Financial Knowledge Base:** Includes resources covering credit scores, banking, deposit insurance, and income tax.

## Tech Stack

| Component | Technology |
|---|---|
| Frontend | React, Vite |
| Backend | Python, FastAPI |
| AI Model | Groq – GPT-OSS-20B |
| Embeddings | Sentence Transformers |
| Vector Processing | NumPy |
| Document Processing | PyPDF |
| Text-to-Speech | Edge TTS |
| Avatar | Talking Avatar |
| Development Tools | VS Code |

<img width="1162" height="675" alt="95ED8C27-0153-44D5-B53E-E1B805A80A5D_1_105_c" src="https://github.com/user-attachments/assets/69af2734-fcd7-47d6-a1d1-9c6b540f8fbe" />




## How It Works

1. Financial PDF documents are loaded and processed.
2. The documents are divided into smaller text chunks.
3. Sentence Transformers converts the chunks into numerical embeddings.
4. When a user asks a question, the system retrieves the most relevant document sections.
5. The retrieved information is passed to the AI model through the Groq API.
6. The chatbot generates a response based on the retrieved context.
7. Edge TTS converts the response into speech, which is played through the animated 3D avatar.

## Installation and Setup

### Prerequisites

- Python 3.12+
- Node.js and npm
- Groq API key
- Visual Studio Code


## Current Scope

FinBot currently focuses on answering questions using its available financial PDF knowledge base. Its responses depend on the information contained in the uploaded documents and the retrieved context.

## Future Improvements

- Support for additional financial documents and topics.
- Improved voice-based conversations.
- Multilingual financial assistance.
- More advanced document retrieval and response accuracy.
- Expanded financial tools and interactive features.



---

*Built as an AI/ML project exploring Retrieval-Augmented Generation, conversational AI, and interactive voice-based interfaces.*
