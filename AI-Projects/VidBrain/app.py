import os

import streamlit as st

from rag_engine import build_vector_store, create_rag_chain
from utils.chat_history import format_chat_history
from utils.extract_vid_id import extract_video_id
from utils.transcript import fetch_youtube_transcript

os.environ["HF_HUB_DISABLE_IMPLICIT_TOKEN"] = "1"

st.set_page_config(
    page_title="VidBrain | Learn from YouTube",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)


@st.cache_data(ttl=86400, show_spinner=False)
def get_cached_transcript(video_id: str):
    """Cache successful transcripts for 24 hours to conserve provider quotas."""
    return fetch_youtube_transcript(video_id)


def get_groq_api_key():
    """Read the Groq key from Streamlit secrets or environment."""
    try:
        key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        key = ""
    return key or os.getenv("GROQ_API_KEY", "")


def initialize_state():
    defaults = {
        "vector_store": None,
        "current_video_id": None,
        "chat_history": [],
        "transcript_provider": None,
        "source_label": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


initialize_state()

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');
    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    .stApp { background: linear-gradient(180deg, rgba(124,108,242,.055), transparent 360px); }
    [data-testid="stHeader"] { background: transparent; }
    .block-container { padding-top: 2.2rem; padding-bottom: 3rem; max-width: 1180px; }
    .hero { padding: 1.7rem 1.9rem; border: 1px solid rgba(124,108,242,.20); border-radius: 22px; background: linear-gradient(120deg, rgba(124,108,242,.13), rgba(89,184,220,.08)); margin-bottom: 1.25rem; }
    .hero-kicker { color: #7969e8; font-size: .78rem; font-weight: 800; letter-spacing: .13em; text-transform: uppercase; }
    .hero h1 { font-size: clamp(2rem, 4vw, 3rem); line-height: 1.1; margin: .35rem 0 .55rem; font-weight: 800; letter-spacing: -.045em; }
    .hero p { margin: 0; color: var(--text-color); opacity: .78; font-size: 1.02rem; }
    .step-card { border: 1px solid rgba(128,128,128,.20); border-radius: 16px; padding: 1rem 1.1rem; height: 100%; background: rgba(128,128,128,.035); }
    .step-number { color: #7969e8; font-size: .76rem; font-weight: 800; letter-spacing: .1em; }
    .step-title { font-size: 1rem; font-weight: 700; margin: .25rem 0; }
    .step-copy { opacity: .72; font-size: .86rem; line-height: 1.45; }
    div[data-testid="stTextInput"] input, div[data-testid="stTextArea"] textarea { border-radius: 12px; }
    div.stButton > button, div[data-testid="stFormSubmitButton"] button { border-radius: 12px; font-weight: 700; min-height: 2.8rem; }
    div[data-testid="stChatMessage"] { border: 1px solid rgba(128,128,128,.12); border-radius: 16px; padding: .9rem 1rem; }
    .small-muted { opacity: .68; font-size: .84rem; }
    [data-testid="stSidebar"] { border-right: 1px solid rgba(128,128,128,.14); }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("## 🧠 VidBrain")
    st.caption("Your personal video study companion")
    st.divider()
    if st.session_state.vector_store is not None:
        st.success("Learning assistant is ready")
        st.caption(f"Source: {st.session_state.source_label or 'Video transcript'}")
        if st.session_state.transcript_provider:
            st.caption(f"Transcript provider: {st.session_state.transcript_provider}")
        if st.button("Clear current lesson", use_container_width=True):
            st.session_state.vector_store = None
            st.session_state.current_video_id = None
            st.session_state.chat_history = []
            st.session_state.transcript_provider = None
            st.session_state.source_label = None
            st.rerun()
        if st.button("Clear conversation", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()
    else:
        st.info("Add a video or paste a transcript to begin.")
    st.divider()
    st.markdown("### How it works")
    st.markdown(
        "1. **Add a source** — YouTube URL or transcript.\n"
        "2. **Build your lesson** — VidBrain indexes the content.\n"
        "3. **Ask questions** — Explore concepts in plain language."
    )
    st.divider()
    st.markdown("### Built with")
    st.caption("Streamlit · LangChain · Hugging Face · FAISS · Groq")
    st.caption("Answers are grounded in the transcript, but may not cover every detail.")

st.markdown(
    """
    <section class="hero">
      <div class="hero-kicker">Your AI-powered study space</div>
      <h1>Understand more.<br>Rewatch less.</h1>
      <p>Turn a YouTube lesson into a searchable learning assistant. Ask questions and get clear answers from the video's transcript.</p>
    </section>
    """,
    unsafe_allow_html=True,
)

step_cols = st.columns(3)
steps = [
    ("01", "Add a lesson", "Paste a YouTube link or bring your own transcript."),
    ("02", "Build your study space", "VidBrain fetches and indexes the lesson content."),
    ("03", "Ask anything", "Ask follow-ups and revisit ideas in one conversation."),
]
for column, (number, title, copy) in zip(step_cols, steps):
    with column:
        st.markdown(
            f'<div class="step-card"><div class="step-number">{number}</div>'
            f'<div class="step-title">{title}</div><div class="step-copy">{copy}</div></div>',
            unsafe_allow_html=True,
        )

st.write("")
youtube_tab, manual_tab = st.tabs(["▶️  YouTube video", "📝  Paste transcript"])

with youtube_tab:
    st.markdown("#### Start with a YouTube video")
    with st.form("youtube_form"):
        video_url = st.text_input(
            "YouTube URL",
            placeholder="https://www.youtube.com/watch?v=...",
            help="Supports standard YouTube, youtu.be, Shorts, embed and Live links.",
        )
        analyze_video = st.form_submit_button(
            "✨  Build my learning assistant",
            type="primary",
            use_container_width=True,
        )
    if analyze_video:
        video_id = extract_video_id(video_url.strip())
        if not video_id:
            st.error("That link doesn't look like a supported YouTube URL. Check it and try again.")
        else:
            try:
                with st.status("Preparing your learning assistant...", expanded=True) as status:
                    st.write("Checking transcript providers...")
                    transcript, provider = get_cached_transcript(video_id)
                    if not transcript or not transcript.strip():
                        raise ValueError("No usable captions were found for this video.")
                    st.write("Building the searchable lesson index...")
                    vector_store = build_vector_store(transcript)
                    st.session_state.vector_store = vector_store
                    st.session_state.current_video_id = video_id
                    st.session_state.chat_history = []
                    st.session_state.transcript_provider = provider
                    st.session_state.source_label = f"YouTube · {video_id}"
                    status.update(label="Your learning assistant is ready!", state="complete", expanded=False)
                st.success(f"Transcript loaded with {provider}. Ask your first question below.")
            except Exception as error:
                st.error("VidBrain couldn't prepare this video.")
                with st.expander("What went wrong?"):
                    st.write(str(error))
                st.caption("Try again later or use the manual transcript tab.")

with manual_tab:
    st.markdown("#### Bring your own transcript")
    st.caption("Useful when captions are unavailable or a video provider is temporarily limited.")
    with st.form("manual_form"):
        manual_transcript = st.text_area(
            "Transcript text",
            height=210,
            placeholder="Paste the transcript or captions here...",
        )
        manual_label = st.text_input(
            "Lesson name (optional)",
            placeholder="e.g. Neural networks — introduction",
        )
        build_manual = st.form_submit_button(
            "✨  Build from transcript",
            type="primary",
            use_container_width=True,
        )
    if build_manual:
        if not manual_transcript.strip():
            st.error("Please paste some transcript text first.")
        else:
            try:
                with st.status("Building your learning assistant...", expanded=True) as status:
                    st.write("Splitting the transcript into searchable sections...")
                    vector_store = build_vector_store(manual_transcript)
                    st.session_state.vector_store = vector_store
                    st.session_state.current_video_id = "manual-transcript"
                    st.session_state.chat_history = []
                    st.session_state.transcript_provider = "Manual transcript"
                    st.session_state.source_label = manual_label.strip() or "Manual transcript"
                    status.update(label="Your learning assistant is ready!", state="complete", expanded=False)
                st.success("Transcript indexed. Ask your first question below.")
            except Exception as error:
                st.error("VidBrain couldn't process this transcript.")
                with st.expander("What went wrong?"):
                    st.write(str(error))

if st.session_state.vector_store is not None:
    st.divider()
    lesson_col, provider_col = st.columns([3, 1])
    with lesson_col:
        st.markdown("### Your lesson is ready")
        st.caption(st.session_state.source_label or "Transcript loaded")
    with provider_col:
        st.metric("Transcript source", st.session_state.transcript_provider or "Ready")

    if st.session_state.current_video_id and st.session_state.current_video_id != "manual-transcript":
        st.video(f"https://www.youtube.com/watch?v={st.session_state.current_video_id}")

    st.markdown("### Ask your lesson")
    st.caption("Ask for a simple explanation, an example, a summary, or a follow-up question.")
    if not st.session_state.chat_history:
        st.markdown(
            '<div class="step-card"><strong>💡 Try a question</strong><br>'
            '<span class="small-muted">“Explain the main idea in simple words.” · '
            '“Give me an example.” · “What should I remember?”</span></div>',
            unsafe_allow_html=True,
        )

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_question = st.chat_input("Ask something from this lesson...")
    if user_question:
        st.session_state.chat_history.append({"role": "user", "content": user_question})
        with st.chat_message("user"):
            st.markdown(user_question)
        with st.chat_message("assistant"):
            api_key = get_groq_api_key()
            if not api_key:
                answer = "The answer service is not configured yet. Please add GROQ_API_KEY to Streamlit Secrets."
                st.error(answer)
            else:
                os.environ["GROQ_API_KEY"] = api_key
                try:
                    with st.spinner("Finding the relevant parts of your lesson..."):
                        rag_chain = create_rag_chain(st.session_state.vector_store)
                        previous_messages = format_chat_history(st.session_state.chat_history[:-1])
                        response = rag_chain.invoke(
                            {"input": user_question, "chat_history": previous_messages}
                        )
                        answer = response.get(
                            "answer",
                            "I couldn't generate an answer. Please try asking in a different way.",
                        )
                    st.markdown(answer)
                except Exception:
                    answer = "I ran into a temporary problem while generating the answer. Please try again."
                    st.error(answer)
            st.session_state.chat_history.append({"role": "assistant", "content": answer})
else:
    st.info("Your study space will appear here after you build a learning assistant.")
    st.caption("Tip: use the manual transcript option if automatic captions are unavailable.")
