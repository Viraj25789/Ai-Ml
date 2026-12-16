# VidBrain — YouTube Learning Assistant

![VidBrain tests](https://github.com/Viraj25789/Ai-Ml/actions/workflows/vidbrain-tests.yml/badge.svg)

**VidBrain turns a YouTube lesson into a searchable AI study space.** Add a video, let it prepare the transcript, and ask questions in natural language.

<p align="center"><a href="https://hhq5vnpgvfnttshni3fgrl.streamlit.app/"><strong>🚀 Open the live VidBrain app</strong></a></p>

## What you can do

- Ask questions about a YouTube video's transcript.
- Use automatic transcript retrieval with Supadata as the primary provider.
- Automatically fall back to FreeTranscriptAPI when Supadata is unavailable, quota-limited, or has no native captions.
- Paste a transcript manually when automatic retrieval is unavailable.
- Ask follow-up questions using conversation history.
- Get answers designed to stay grounded in the supplied transcript.

## How it works

1. **Get the transcript:** Supadata is tried first; FreeTranscriptAPI is the backup.
2. **Prepare the lesson:** LangChain splits the transcript into overlapping sections.
3. **Create semantic search:** Hugging Face embeddings are indexed in FAISS.
4. **Answer questions:** relevant sections are retrieved and passed to the Groq language model.
5. **Continue learning:** chat history helps interpret follow-up questions.

## Tech stack

| Area | Technology |
|---|---|
| UI | Streamlit |
| Language | Python |
| RAG orchestration | LangChain |
| Embeddings | Hugging Face paraphrase-multilingual-MiniLM-L12-v2 |
| Vector search | FAISS |
| LLM | Groq openai/gpt-oss-20b |
| Primary transcript provider | Supadata (native captions) |
| Backup transcript provider | FreeTranscriptAPI |

## Project structure

~~~text
VidBrain/
├── app.py
├── rag_engine.py
├── requirements.txt
├── README.md
├── tests/
│   └── test_vidbrain.py
└── utils/
    ├── chat_history.py
    ├── extract_vid_id.py
    └── transcript.py
~~~

## Run locally

### 1. Clone the repository

~~~bash
git clone https://github.com/Viraj25789/Ai-Ml.git
cd Ai-Ml/AI-Projects/VidBrain
~~~

### 2. Create and activate a virtual environment

Windows:

~~~powershell
python -m venv .venv
.venv\\Scripts\\activate
~~~

### 3. Install dependencies

~~~bash
python -m pip install -r requirements.txt
~~~

### 4. Configure API keys

Create .streamlit/secrets.toml inside the VidBrain folder:

~~~toml
GROQ_API_KEY = "your-groq-api-key"
SUPADATA_API_KEY = "your-supadata-api-key"
~~~

- Groq provides answer generation.
- Supadata is the preferred transcript provider.
- If Supadata is not configured, VidBrain attempts the FreeTranscriptAPI backup.
- Never commit real keys or the .streamlit/secrets.toml file to GitHub.

### 5. Start the app

~~~bash
streamlit run app.py
~~~

Open the local URL printed in the terminal (usually http://localhost:8501).

## Run tests

From the VidBrain directory:

~~~bash
python -m unittest discover -s tests -v
~~~

The test suite mocks external transcript-provider calls. It checks supported YouTube URL formats, chat-history conversion, successful transcript retrieval, provider failover, and provider error handling. Tests do not require live provider requests or a Groq key.

GitHub Actions runs the tests automatically: [VidBrain test workflow](../../.github/workflows/vidbrain-tests.yml).

## Deploy on Streamlit Community Cloud

1. Connect the GitHub repository to Streamlit Community Cloud.
2. Select the main branch.
3. Set the app's main file path to AI-Projects/VidBrain/app.py.
4. Add the required keys in the app's Settings → Secrets:

~~~toml
GROQ_API_KEY = "your-groq-api-key"
SUPADATA_API_KEY = "your-supadata-api-key"
~~~

5. Deploy or reboot the app after changing dependencies or secrets.

## Important behavior and limitations

- Automatic retrieval requires captions accessible to at least one transcript provider.
- Supadata is checked first for each uncached video. Successful transcript results are cached for 24 hours, so reopening the same video during that period reuses the cached provider result.
- FreeTranscriptAPI's anonymous tier is rate-limited by IP. Visitors to a hosted app may share an outbound IP, so the backup is not unlimited.
- If both providers are unavailable, paste the transcript manually or retry later.
- The FAISS index and conversation are held in the Streamlit session; they are not a permanent database.
- Transcript coverage and quality affect answer quality. VidBrain aims to say when the transcript does not support an answer, but AI output is not a formal guarantee of perfect grounding.
- A working Groq API key is required to ask questions.