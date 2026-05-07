# AI Plant Doctor - Intelligent Plant Disease Detection System

## 🌱 Overview

AI Plant Doctor is an end-to-end machine learning system that detects plant diseases from leaf images using deep learning. It provides disease identification, severity assessment, treatment recommendations, and explainable AI visualizations.

## 🎯 Features

- **Disease Detection**: Identifies plant diseases using MobileNetV2 CNN
- **Top-3 Predictions**: Shows the most likely diseases with confidence scores
- **Severity Assessment**: Classifies disease severity (Mild/Medium/Severe)
- **Treatment Recommendations**: Provides organic and chemical treatment options
- **Explainable AI**: Grad-CAM heatmaps show affected regions
- **Modern Web UI**: Streamlit-based dashboard with professional design

## 🧠 Tech Stack

- **Backend**: Python 3.10+, TensorFlow/Keras
- **Frontend**: Streamlit
- **Computer Vision**: OpenCV
- **Data Processing**: NumPy, Pandas
- **Visualization**: Matplotlib

## 📁 Project Structure

```
AI_Plant_Doctor/
│
├── app.py                  # Streamlit frontend application
├── model.py                # CNN model architecture (MobileNetV2)
├── train.py                # Model training pipeline
├── predict.py              # Inference and prediction logic
├── utils.py                # Helper functions and utilities
├── gradcam.py              # Explainable AI (Grad-CAM) module
│
├── models/
│     └── best_model.h5     # Trained model weights
│
├── dataset/
│     ├── train/            # Training images
│     └── test/             # Test images
│
├── requirements.txt         # Python dependencies
└── README.md               # Project documentation
```

## 🚀 Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd AI_Plant_Doctor
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 📊 Dataset Preparation

1. Download a plant disease dataset (e.g., PlantVillage dataset)
2. Organize images into class folders under `dataset/train/` and `dataset/test/`
3. Ensure folder names match the class names in `utils.py`

Example structure:
```
dataset/
├── train/
│   ├── Apple___Apple_scab/
│   ├── Apple___healthy/
│   └── ...
└── test/
    ├── Apple___Apple_scab/
    ├── Apple___healthy/
    └── ...
```

## 🏃‍♂️ Training

1. Place your dataset in the `dataset/` folder
2. Run the training script:
   ```bash
   python train.py
   ```
3. The best model will be saved to `models/best_model.h5`

## 🌐 Running the Application

1. Ensure the trained model exists in `models/best_model.h5`
2. Start the Streamlit app:
   ```bash
   streamlit run app.py
   ```
3. Open your browser to `http://localhost:8501`

## 🔍 Usage

1. **Upload Image**: Select a leaf image using the file uploader
2. **View Results**: See disease prediction, confidence, and severity
3. **Treatment**: Get organic and chemical treatment recommendations
4. **Explainability**: View Grad-CAM heatmap showing affected areas
5. **Download**: Save results as a text file

## 🧠 Model Architecture

- **Base Model**: MobileNetV2 (pretrained on ImageNet)
- **Fine-tuning**: Custom classifier head
- **Layers**:
  - Global Average Pooling
  - Dense(256, ReLU)
  - Dropout(0.3)
  - Dense(num_classes, Softmax)

## 📈 Performance

- **Accuracy**: ~95% on test set (depends on dataset)
- **Inference Time**: < 1 second per image
- **Supported Classes**: 38 plant disease types

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors

- Your Name - AI/ML Engineer

## 🙏 Acknowledgments

- PlantVillage dataset for training data
- TensorFlow/Keras for deep learning framework
- Streamlit for web application framework