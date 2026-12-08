from pypdf import PdfReader
import streamlit as st
from google import genai
import re

st.title("Abbreviation Index Generator")


file = st.file_uploader(
    "Upload article(s)",
    type=["pdf"]
)

context = ""

if file is not None:

    if file.type == "application/pdf":

        reader = PdfReader(file)

        for page in reader.pages:
            context += page.extract_text()

        candidates = set(re.findall(r'\b[A-Z]{2,}\b', context))

    else:
        context = file.read().decode("utf-8")

if st.button("Submit"):

    prompt = f"""
    For each abbreviation below, find its full meaning in the document.

    RETURN ONLY:

    ABBREVIATION | Meaning

    If a meaning cannot be determined, write UNKNOWN.

    Abbreviations:
    {', '.join(sorted(candidates))}

    """

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature":0
        }
    )

    st.subheader("Abbreviation Index")
    st.markdown(response["message"]["content"])
