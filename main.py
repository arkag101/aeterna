import streamlit as st
from google import genai

st.title("Aeterna Metabolic Coach")

user_input = st.text_area("Enter your meal log")
image_file = st.file_uploader("Upload Meal Photo", type=["jpg", "jpeg", "png"])

if st.button("Analyze"):
    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"].strip())
    
    contents = [user_input]
    if image_file is not None:
        import PIL.Image
        img = PIL.Image.open(image_file)
        contents.append(img)
        
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=contents,
    )
    st.write(response.text)
