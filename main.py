import streamlit as st
from PIL import Image
import numpy as np

st.title("🖼️ Image B/W or Color Detector")

uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])

def is_grayscale(img):
    if img.mode != "RGB":
        img = img.convert("RGB")
    np_img = np.array(img)
    if len(np_img.shape) == 3:
        r, g, b = np_img[:,:,0], np_img[:,:,1], np_img[:,:,2]
        return np.array_equal(r, g) and np.array_equal(g, b)
    return True  # If it's a 2D array, it's grayscale

if uploaded_file:
    img = Image.open(uploaded_file)
    st.image(img, caption='Uploaded Image',use_container_width=True)

    if is_grayscale(img):
        st.success("✅ The image is black and white (grayscale).")
    else:
        st.warning("🌈 The image is in color.")
