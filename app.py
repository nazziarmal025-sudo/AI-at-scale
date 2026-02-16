import streamlit as st
from transformers import pipeline

st.set_page_config(page_title="AI Streamlit Docker Demo", layout="centered")
st.title("🤖 AI Demo (Streamlit + Docker)")

@st.cache_resource
def load_model():
    # Small model to keep it simple (CPU)
    return pipeline("text-generation", model="distilgpt2")

generator = load_model()

prompt = st.text_area("Enter a prompt:", value="Write a short paragraph about Docker for AI engineers.")
max_len = st.slider("Max length", 20, 120, 60)

if st.button("Generate"):
    with st.spinner("Generating..."):
        out = generator(prompt, max_length=max_len, do_sample=True, temperature=0.9)
    st.subheader("Output")
    st.write(out[0]["generated_text"])
