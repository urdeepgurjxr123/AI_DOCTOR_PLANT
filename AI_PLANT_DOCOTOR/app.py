import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image
import io
import base64
from predict import load_trained_model, predict_disease
from gradcam import generate_gradcam
from utils import convert_image_to_rgb
import numpy as np

# Page config
st.set_page_config(
    page_title="AI Plant Doctor",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern UI
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #2E8B57;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sidebar-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2E8B57;
        margin-bottom: 1rem;
    }
    .prediction-card {
        background-color: #f0f8f0;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #2E8B57;
        margin-bottom: 1rem;
    }
    .severity-mild {
        background-color: #d4edda;
        color: #155724;
        padding: 0.5rem;
        border-radius: 5px;
        display: inline-block;
    }
    .severity-medium {
        background-color: #fff3cd;
        color: #856404;
        padding: 0.5rem;
        border-radius: 5px;
        display: inline-block;
    }
    .severity-severe {
        background-color: #f8d7da;
        color: #721c24;
        padding: 0.5rem;
        border-radius: 5px;
        display: inline-block;
    }
    .treatment-card {
        background-color: #e7f3ff;
        padding: 1rem;
        border-radius: 10px;
        margin-top: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown('<div class="sidebar-header">🌱 AI Plant Doctor</div>', unsafe_allow_html=True)
page = st.sidebar.radio("Navigation", ["Home", "About"])

if page == "Home":
    st.markdown('<div class="main-header">AI Plant Doctor</div>', unsafe_allow_html=True)
    st.markdown("### Intelligent Plant Disease Detection System")
    st.markdown("Upload a leaf image to detect diseases, get severity assessment, and receive treatment recommendations.")

    # Load model
    model = load_trained_model()
    if model is None:
        st.error("Model not found. Please train the model first using train.py")
    else:
        # File uploader - Support all image formats
        uploaded_file = st.file_uploader("Choose a leaf image...", type=["jpg", "jpeg", "png", "gif", "bmp", "webp", "tiff", "ico"])

        if uploaded_file is not None:
            # Display image
            image = Image.open(uploaded_file)
            st.image(image, caption='Uploaded Image', use_column_width=True)

            # Save temp image - Convert all formats to RGB for processing
            temp_path = "temp_image.jpg"
            image_rgb = convert_image_to_rgb(image)
            image_rgb.save(temp_path, 'JPEG', quality=95)

            # Predict
            with st.spinner('Analyzing image...'):
                results = predict_disease(temp_path, model)

            if results:
                # Layout
                col1, col2 = st.columns(2)

                with col1:
                    st.subheader("📷 Image Preview")
                    st.image(image, use_column_width=True)

                    # Grad-CAM
                    st.subheader("🔍 Explainability (Grad-CAM)")
                    try:
                        heatmap = generate_gradcam(temp_path, model)
                        st.image(heatmap, caption='Affected Regions', use_column_width=True)
                    except Exception as e:
                        st.warning("Grad-CAM visualization failed.")

                with col2:
                    st.subheader("🔬 Analysis Results")

                    # Top prediction
                    top_result = results[0]
                    st.markdown(f"""
                    <div class="prediction-card">
                        <h3>{top_result['disease'].replace('___', ' - ')}</h3>
                        <p><strong>Confidence:</strong> {top_result['confidence']:.2%}</p>
                        <p><strong>Severity:</strong> <span class="severity-{top_result['severity'].lower()}">{top_result['severity']}</span></p>
                    </div>
                    """, unsafe_allow_html=True)

                    # Treatment
                    st.markdown('<div class="treatment-card">', unsafe_allow_html=True)
                    st.markdown("**🩺 Treatment Recommendations:**")
                    st.markdown(f"**Organic:** {top_result['treatment']['organic']}")
                    st.markdown(f"**Chemical:** {top_result['treatment']['chemical']}")
                    st.markdown('</div>', unsafe_allow_html=True)

                # Top 3 predictions chart
                st.subheader("📊 Top 3 Predictions")
                confidences = [res['confidence'] for res in results]
                diseases = [res['disease'].replace('___', ' - ') for res in results]

                fig, ax = plt.subplots()
                ax.barh(diseases, confidences, color=['#2E8B57', '#32CD32', '#90EE90'])
                ax.set_xlabel('Confidence')
                ax.set_title('Prediction Confidences')
                st.pyplot(fig)

                # Download results
                st.subheader("💾 Download Results")
                result_text = f"""
Disease: {top_result['disease']}
Confidence: {top_result['confidence']:.2%}
Severity: {top_result['severity']}
Organic Treatment: {top_result['treatment']['organic']}
Chemical Treatment: {top_result['treatment']['chemical']}
                """
                b64 = base64.b64encode(result_text.encode()).decode()
                href = f'<a href="data:file/txt;base64,{b64}" download="plant_doctor_results.txt">Download Results</a>'
                st.markdown(href, unsafe_allow_html=True)

elif page == "About":
    st.markdown('<div class="main-header">About AI Plant Doctor</div>', unsafe_allow_html=True)
    st.markdown("""
    ### 🌟 Features
    - **Deep Learning Model**: Uses MobileNetV2 for accurate disease detection
    - **Explainable AI**: Grad-CAM visualization shows affected regions
    - **Severity Assessment**: Automatic severity classification
    - **Treatment Recommendations**: Organic and chemical treatment suggestions
    - **Modern UI**: Product-like dashboard built with Streamlit

    ### 🧠 Tech Stack
    - TensorFlow/Keras
    - Streamlit
    - OpenCV
    - NumPy, Pandas

    ### 📚 How to Use
    1. Train the model using `train.py` with your dataset
    2. Run `streamlit run app.py`
    3. Upload a leaf image
    4. View results and download report
    """)