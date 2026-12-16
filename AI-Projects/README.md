# AI & Generative AI Projects

This folder contains projects that use language models, transcripts and retrieval workflows.

## Projects

| Project | Main focus | Technologies |
|---|---|---|
| [VidBrain](VidBrain/) | Ask questions about a YouTube video's accessible transcript using retrieval-augmented generation | Python, Streamlit, LangChain, Hugging Face, FAISS, Groq |
| [AI Teaching Assistant](AI%20Teaching%20Assistant/) | Search learning materials and answer questions with relevant video context | Python, Whisper, Ollama and RAG components |

## Important distinction

VidBrain retrieves from a single YouTube video's transcript during a session. The AI Teaching Assistant is a separate learning workflow with its own material-processing setup. Check each README for the exact requirements and limitations.

## Run locally

Each project has a separate requirements file and setup instructions. Do not assume that installing one project's dependencies is sufficient for the other.
