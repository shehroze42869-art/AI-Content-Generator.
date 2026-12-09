import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(page_title="AI Content Generator", page_icon="✍️", layout="centered")

st.title("✍️ AI Content Generator")
st.write("Create blog posts, social media captions, and professional emails with Generative AI.")
st.divider()

CONTENT_TEMPLATES = {
    "Blog Post": "Write an engaging, well-structured blog post",
    "Instagram Caption": "Write an engaging Instagram caption with a suitable call to action",
    "Professional Email": "Write a clear and professional email",
}


def build_prompt(content_type: str, topic: str, tone: str, length: str) -> str:
    """Build a reusable prompt from the user's selected options."""
    return f"""{CONTENT_TEMPLATES[content_type]}.

Topic or details: {topic}
Tone: {tone}
Length: {length}

Make the writing original, clear, useful, and appropriate for the selected format.
Do not invent facts, names, statistics, or contact details. If information is missing,
keep the wording general rather than making it up."""


def get_api_key():
    return os.getenv("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY", None)


with st.form("generator_form"):
    content_type = st.selectbox("Choose content type", list(CONTENT_TEMPLATES.keys()))
    topic = st.text_area("Enter your topic or details", placeholder="Example: Why learning Python is useful", height=100)
    tone = st.selectbox("Choose writing tone", ["Professional", "Friendly", "Creative", "Formal", "Funny"])
    length = st.selectbox("Choose content length", ["Short", "Medium", "Long"])
    submitted = st.form_submit_button("✨ Generate content", use_container_width=True)

if submitted:
    api_key = get_api_key()
    if not topic.strip():
        st.warning("Please enter a topic or some details first.")
    elif not api_key:
        st.error("Gemini API key not found. Add GEMINI_API_KEY to your .env file. See README.md for setup.")
    else:
        try:
            client = genai.Client(api_key=api_key)
            prompt = build_prompt(content_type, topic.strip(), tone, length)
            with st.spinner("Generating your content..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt,
                )
            generated_text = response.text or "The model returned an empty response. Please try again."
            st.session_state["generated_text"] = generated_text
            st.session_state["generated_type"] = content_type
        except Exception as exc:
            st.error(f"Something went wrong: {exc}")

if st.session_state.get("generated_text"):
    st.divider()
    st.subheader("Your generated content")
    st.caption(st.session_state.get("generated_type", "Generated content"))
    st.write(st.session_state["generated_text"])
    st.download_button(
        "⬇️ Download as text file",
        data=st.session_state["generated_text"],
        file_name="generated_content.txt",
        mime="text/plain",
        use_container_width=True,
    )

st.divider()
st.caption("Generative AI Mini Project · Content Generator with Reusable Prompt Templates")
