# AI Video Assistant

An AI-powered video assistant that transcribes YouTube videos, generates summaries, and answers context-aware questions using Retrieval-Augmented Generation (RAG).

## Tech Stack
- **Language:** Python
- **Frontend:** Streamlit
- **Transcription:** OpenAI Whisper
- **Video Extraction:** yt-dlp, FFmpeg
- **RAG Framework:** LangChain
- **Vector Database:** ChromaDB
- **Embeddings:** HuggingFace (all-MiniLM-L6-v2)

## Features
- Extract audio from YouTube videos.
- Convert video audio into text using Whisper.
- Generate concise video summaries.
- Split transcripts into chunks for efficient retrieval.
- Generate and store text embeddings in ChromaDB.
- Ask questions about video content using RAG.
- Retrieve relevant transcript sections for context-aware answers.
- Generate AI-powered responses using Groq LLM.
