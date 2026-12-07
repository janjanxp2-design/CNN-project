import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# Page ki basic settings
st.set_page_config(page_title="Real vs AI Image Detector", page_icon="🔍", layout="centered")

st.title("🔍 Real vs AI-Generated Image Detector")
st.write("Koi bhi tasveer upload karein aur check karein ke woh **Asli (REAL)** hai ya **AI se banayi gayi (FAKE)**.")

# Model load karein (cache ke saath taake baar baar load na ho)
@st.cache_resource
def load_cnn_model():
    return tf.keras.models.load_model("real_vs_ai_model.keras")

model = load_cnn_model()

# Image uploader
uploaded_file = st.file_uploader("Tasveer chunein (JPG, JPEG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Image display karein
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded Image", use_container_width=True)

    # Image ko model ke input size (32x32) par resize karein
    # Note: Agar aap ne model (128, 128) par train kiya tha to yahan (128, 128) likhein
    img_resized = image.resize((32, 32))
    img_array = np.array(img_resized, dtype=np.float32)
    img_batch = np.expand_dims(img_array, axis=0)  # Shape: (1, 32, 32, 3)

    # Prediction karein
    prediction = model.predict(img_batch)[0][0]

    # Alphabetical order ke mutabiq: 0 = FAKE, 1 = REAL
    st.subheader("Result:")
    if prediction >= 0.5:
        confidence = prediction * 100
        st.success(f"✅ Yeh **REAL (Asli)** tasveer hai! (Confidence: **{confidence:.2f}%**)")
        st.progress(float(prediction))
    else:
        confidence = (1 - prediction) * 100
        st.error(f"🤖 Yeh **FAKE (AI-Generated)** tasveer hai! (Confidence: **{confidence:.2f}%**)")
        st.progress(float(1 - prediction))