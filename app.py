import streamlit as st
import os
from predict import predict_image
from PIL import Image

st.title("♻️ AI Waste Classifier")

st.write("Waste Classified as: Plastic, Organic, Hazardous, Recyclable")

uploaded = st.file_uploader("Upload a waste image", type=["png", "jpg", "jpeg"])

if uploaded:
    with open('temp.jpg', 'wb') as f:
        f.write(uploaded.read())
    st.image('temp.jpg', caption='uploaded image', use_container_width=True)
    label, confidence = predict_image('temp.jpg')
    st.success(f"Predicted Category: {label}**({confidence:.2f}, confidence)")
