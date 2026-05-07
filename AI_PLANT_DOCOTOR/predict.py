import numpy as np
from tensorflow.keras.models import load_model
from utils import preprocess_image, get_class_names, get_treatment_recommendations, get_severity

def load_trained_model(model_path='models/best_model.h5'):
    """
    Load the trained model.
    """
    try:
        model = load_model(model_path)
        return model
    except Exception as e:
        print(f"Error loading model: {e}")
        return None

def predict_disease(image_path, model):
    """
    Predict the disease from the image.
    Returns top-3 predictions with confidences.
    """
    # Preprocess image
    processed_image = preprocess_image(image_path)

    # Predict
    predictions = model.predict(processed_image)[0]

    # Get class names
    class_names = get_class_names()

    # Get top-3 indices
    top_indices = np.argsort(predictions)[-3:][::-1]

    results = []
    for idx in top_indices:
        disease = class_names[idx]
        confidence = predictions[idx]
        severity, color = get_severity(confidence)
        treatment = get_treatment_recommendations().get(disease, get_treatment_recommendations()['default'])
        results.append({
            'disease': disease,
            'confidence': confidence,
            'severity': severity,
            'severity_color': color,
            'treatment': treatment
        })

    return results

if __name__ == "__main__":
    # Example usage
    model = load_trained_model()
    if model:
        # Replace with actual image path
        results = predict_disease('path/to/image.jpg', model)
        for res in results:
            print(res)