import streamlit as st
from services.chat_service import qa_run_llm, run_llm
from services.youtube_transcript_api_service import get_youtube_transcript_from_api
from utils.prompt_builder import load_prompt

st.set_page_config(page_title="YouTube Summarizer", layout="centered")

st.title("🎥YouTube Video Summarizer & Q&A")

# ------------------------------------------------
# SESSION STATE
# ------------------------------------------------
if "transcript" not in st.session_state:
    st.session_state.transcript = None

# ------------------------------------------------
# INPUT: YouTube Link
# ------------------------------------------------
link = st.text_input(
    "YouTube Link",
    placeholder="Paste a YouTube video URL (e.g., https://youtube.com/watch?v=...)"
)

if st.button("Extract Transcript"):
    if not link.strip():
        st.warning("❗ Please enter a valid YouTube link.")
    else:
        with st.spinner("Fetching transcript..."):
            transcript = get_youtube_transcript_from_api(link)

        if transcript:
            st.session_state.transcript = transcript
            st.success("✔ Transcript extracted successfully!")
        else:
            st.error("❌ Unable to extract transcript. Try another link.")

# ------------------------------------------------
# SHOW TRANSCRIPT PREVIEW
# ------------------------------------------------
if st.session_state.transcript:
    with st.expander("📄 View Extracted Transcript"):
        # Support: either full string or dict/list
        if isinstance(st.session_state.transcript, str):
            preview_text = st.session_state.transcript[:1500]
        elif isinstance(st.session_state.transcript, list):
            # If format: [{"text": "..."}]
            preview_text = " ".join(
                [item["text"] for item in st.session_state.transcript])[:1500]
        else:
            preview_text = "Transcript format not recognized"

        st.write(preview_text + " ...")


# ------------------------------------------------
# REUSABLE FUNCTION TO RUN PROMPTED LLM
# ------------------------------------------------
def run_generation(prompt_file):
    """Loads prompt and feeds the transcript + prompt into the LLM."""
    if not st.session_state.transcript:
        st.warning("Please extract the transcript first.")
        return

    prompt = load_prompt(prompt_file)

    with st.spinner("Generating..."):
        response = run_llm(prompt, st.session_state.transcript)

    st.write("### Output:")
    st.write(response)


# ------------------------------------------------
# ACTION BUTTONS (STACKED)
# ------------------------------------------------
st.subheader("🧠 Generate Insights")

if st.button("Summarize Video"):
    run_generation("summary_prompt.txt")

if st.button("Generate Q&A"):
    run_generation("qa_prompt.txt")

if st.button("Generate Chapters"):
    run_generation("chapters_prompt.txt")


# ------------------------------------------------
# Ask Custom Questions
# ------------------------------------------------
st.subheader("❓ Ask a Question About the Video")

question = st.text_input("Your Question:")

if st.button("Ask"):
    if not st.session_state.transcript:
        st.warning("Transcript not available.")
    elif not question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Thinking..."):
            answer = qa_run_llm(question, st.session_state.transcript)
        st.write("### Answer:")
        st.write(answer)
