import streamlit as st
from google import genai

st.title("Aeterna Metabolic Coach")

user_input = st.text_area("Enter your meal log")

if st.button("Analyze"):
    client = genai.Client()
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_input,
    )
    st.write(response.text)
