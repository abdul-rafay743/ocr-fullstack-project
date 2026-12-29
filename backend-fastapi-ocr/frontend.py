import streamlit as st
import requests

st.set_page_config(page_title="OCR Web App", layout="centered")
st.title("OCR Image Text Extractor")

# File uploader widget
uploaded_file = st.file_uploader("Upload an Image", type=["jpg", "jpeg", "png"])

# Confidence threshold slider
confidence = st.slider("Minimum Confidence Threshold", 0.0, 1.0, 0.5)

if uploaded_file is not None:
    # Display the uploaded image on screen
    st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)
    
    if st.button("Extract Text"):
        with st.spinner("Processing image through EasyOCR..."):
            # Prepare file and parameters for FastAPI
            files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
            params = {"min_confidence": confidence}
            
            # Request 1: Get Annotated Image
            res_img = requests.post("http://127.0.0.1:8000/ocr/visualize", files=files, params=params)
            if res_img.status_code == 200:
                st.subheader("Visual Detection Output")
                st.image(res_img.content, use_container_width=True)
            else:
                st.error("Error generating visual bounding boxes.")

            # Request 2: Get Extracted Text JSON
            uploaded_file.seek(0)
            res_json = requests.post("http://127.0.0.1:8000/ocr/json", files=files, params=params)
            if res_json.status_code == 200:
                st.subheader("Extracted Text Data")
                st.json(res_json.json())
            else:
                st.error("Error extracting text data.")