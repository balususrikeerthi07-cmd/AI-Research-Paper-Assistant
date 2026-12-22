import os

import streamlit as st
from dotenv import load_dotenv
from google import genai
from pypdf import PdfReader

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.5-flash-lite"

st.set_page_config(page_title="AI Research Paper Assistant", page_icon="📚")
st.title("📚 AI Research Paper Assistant")
st.write("Upload your research paper and explore its contents.")


def ask_ai(prompt):
    try:
        return client.models.generate_content(model=MODEL, contents=prompt).text
    except Exception as e:
        st.error(f"Error: {e}")
        return None


uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file is not None:
    pdf = PdfReader(uploaded_file)
    text = "\n".join(page.extract_text() or "" for page in pdf.pages)

    st.success("PDF uploaded successfully!")
    st.write("Total pages:", len(pdf.pages))
    st.subheader("Extracted Research Paper Text")
    st.text_area("PDF Content", text, height=300)

    # Forget old results when a different PDF is uploaded
    if st.session_state.get("file_id") != uploaded_file.file_id:
        st.session_state.file_id = uploaded_file.file_id
        st.session_state.summary = None
        st.session_state.answer = None

    if st.button("Generate AI Summary"):
        with st.spinner("Generating summary..."):
            st.session_state.summary = ask_ai(
                "Summarize this research paper: objective, method, "
                f"results, limitations.\n\n{text}"
            )

    if st.session_state.summary:
        st.subheader("Research Paper Summary")
        st.write(st.session_state.summary)

    st.subheader("Ask a Question")
    question = st.text_input("Ask something about this paper")

    if st.button("Get Answer") and question:
        with st.spinner("Finding the answer..."):
            st.session_state.answer = ask_ai(
                "Answer using only this paper. If the answer isn't in it, say so."
                f"\n\nPaper:\n{text}\n\nQuestion: {question}"
            )

    if st.session_state.answer:
        st.write(st.session_state.answer)