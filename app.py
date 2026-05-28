import streamlit as st
from generator import generate_content
from dotenv import load_dotenv
import os

load_dotenv()

st.title("Smart Content Generator")

st.sidebar.header("Content Parameters")

content_type = st.sidebar.selectbox("Content Type", ["blog", "email", "linkedin"])
tone = st.sidebar.selectbox("Tone", ["professional", "casual", "formal"])
topic = st.sidebar.text_input("Enter Topic")
keywords = st.sidebar.text_input("SEO Keywords (comma separated)")

if st.sidebar.button("Generate Content"):
    with st.spinner("Generating content..."):
        try:
            result = generate_content(content_type, tone, topic, keywords)
            st.success("Content generated successfully!")
            st.text_area("Generated Content", result, height=400)
        except Exception as e:
            st.error(f"Error generating content: {str(e)}")