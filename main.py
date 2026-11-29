import streamlit as st
from google import genai

st.title("Aeterna Metabolic Coach")

user_input = st.text_area("Enter your meal log")

if st.button("Analyze"):
    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"].strip())
    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=user_input,
    )
    st.write(response.text)
