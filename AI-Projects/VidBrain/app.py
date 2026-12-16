import os

import streamlit as st

from rag_engine import build_vector_store, create_rag_chain
from utils.chat_history import format_chat_history
from utils.extract_vid_id import extract_video_id
from utils.transcript import fetch_youtube_transcript


@st.cache_data(ttl=86400, show_spinner=False)
def get_cached_transcript(video_id):
    """Reuse successful transcripts for 24 hours to conserve provider quotas."""
    return fetch_youtube_transcript(video_id)


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

os.environ["HF_HUB_DISABLE_IMPLICIT_TOKEN"] = "1"

st.set_page_config(
    page_title="VidBrain - YouTube RAG",
    page_icon="🧠",
    layout="centered",
)

st.title("🧠 VidBrain")
st.caption("Turn YouTube tutorials into searchable learning assistants.")

# --------------------------------------------------
# Session state
# --------------------------------------------------

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "current_video_id" not in st.session_state:
    st.session_state.current_video_id = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "video_error" not in st.session_state:
    st.session_state.video_error = None


# --------------------------------------------------
# API key helper
# --------------------------------------------------

def get_groq_api_key():
    """Read the Groq key from Streamlit secrets or environment."""

    try:
        key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        key = ""

    return key or os.getenv("GROQ_API_KEY", "")


# --------------------------------------------------
# YouTube video processing
# --------------------------------------------------

source_mode = st.radio(
    "Transcript source",
    ["Fetch automatically from YouTube", "Paste transcript manually"],
    horizontal=True,
)

video_url = st.text_input(
    "YouTube video URL (optional for manual transcripts)",
    placeholder="https://www.youtube.com/watch?v=...",
)

if source_mode == "Paste transcript manually":
    manual_transcript = st.text_area(
        "Paste the video transcript",
        height=220,
        placeholder="Paste captions or a transcript here...",
        help="If YouTube blocks automatic caption retrieval, open the video's transcript on YouTube and paste it here.",
    )

    if st.button("Build learning assistant", type="primary"):
        if not manual_transcript.strip():
            st.error("Please paste a transcript before continuing.")
        else:
            try:
                with st.spinner("Building search index from your transcript..."):
                    vector_store = build_vector_store(manual_transcript)
                    st.session_state.vector_store = vector_store
                    st.session_state.current_video_id = (
                        extract_video_id(video_url.strip())
                        if video_url.strip()
                        else "manual-transcript"
                    )
                    st.session_state.chat_history = []
                    st.session_state.video_error = None
                st.success("Transcript processed successfully. You can now ask questions.")
            except Exception as error:
                st.session_state.vector_store = None
                st.session_state.current_video_id = None
                st.session_state.video_error = str(error)
                st.error(f"Could not process transcript: {error}")

else:
    # Clear the previous video's data when the automatic URL is removed.
    if not video_url.strip():
        st.session_state.vector_store = None
        st.session_state.current_video_id = None
        st.session_state.chat_history = []
        st.session_state.video_error = None

    if video_url.strip():
        video_id = extract_video_id(video_url.strip())

        if not video_id:
            st.session_state.vector_store = None
            st.session_state.current_video_id = None
            st.session_state.chat_history = []
            st.session_state.video_error = "Please enter a valid YouTube video URL."
            st.error(st.session_state.video_error)

        elif video_id != st.session_state.current_video_id:
            # Clear previous video's data before processing a new video.
            st.session_state.vector_store = None
            st.session_state.current_video_id = None
            st.session_state.chat_history = []
            st.session_state.video_error = None

            try:
                with st.spinner("Fetching transcript and building search index..."):
                    transcript, transcript_provider = get_cached_transcript(video_id)

                    if not transcript:
                        raise ValueError(
                            "No usable transcript was found. "
                            "This video may not have captions enabled."
                        )

                    vector_store = build_vector_store(transcript)

                    st.session_state.vector_store = vector_store
                    st.session_state.current_video_id = video_id

                st.success(f"Video processed successfully using {transcript_provider}. You can now ask questions.")

            except Exception as error:
                st.session_state.vector_store = None
                st.session_state.current_video_id = None
                st.session_state.video_error = str(error)
                st.error(f"Could not process this video: {error}")


# --------------------------------------------------
# Chat interface
# --------------------------------------------------

if st.session_state.vector_store is not None:
    st.divider()
    st.subheader("Ask questions about this video")

    # Show previous messages.
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_question = st.chat_input(
        "Ask something explained in the video..."
    )

    if user_question:
        st.session_state.chat_history.append(
            {"role": "user", "content": user_question}
        )

        with st.chat_message("user"):
            st.markdown(user_question)

        with st.chat_message("assistant"):
            api_key = get_groq_api_key()

            if not api_key:
                answer = (
                    "Groq API key is missing. Add `GROQ_API_KEY` "
                    "to your Streamlit secrets or environment variables."
                )
                st.error(answer)

            else:
                os.environ["GROQ_API_KEY"] = api_key

                try:
                    with st.spinner("Searching the transcript..."):
                        rag_chain = create_rag_chain(
                            st.session_state.vector_store
                        )

                        # Exclude the current question: it is already passed
                        # separately as the chain's input.
                        previous_messages = format_chat_history(
                            st.session_state.chat_history[:-1]
                        )

                        response = rag_chain.invoke(
                            {
                                "input": user_question,
                                "chat_history": previous_messages,
                            }
                        )

                        answer = response.get(
                            "answer",
                            "I could not generate an answer. Please try again.",
                        )

                    st.markdown(answer)

                except Exception as error:
                    answer = (
                        "I encountered a problem while generating the answer. "
                        "Please try again."
                    )
                    st.error(answer)
                    st.caption(f"Technical detail: {error}")

            st.session_state.chat_history.append(
                {"role": "assistant", "content": answer}
            )

else:
    # Clear the previous video's session data when the URL is removed.
    st.session_state.vector_store = None
    st.session_state.current_video_id = None
    st.session_state.chat_history = []
    st.session_state.video_error = None
    st.info("Paste a YouTube URL above to start learning from a video.")
