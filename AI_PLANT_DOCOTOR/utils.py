import cv2
import numpy as np
from tensorflow.keras.preprocessing.image import img_to_array
from PIL import Image

def convert_image_to_rgb(image):
    """
    Convert any image mode to RGB.
    Handles: RGBA, LA, P, CMYK, 1 (binary), L (grayscale), etc.
    """
    if image.mode == 'RGB':
        return image
    elif image.mode == 'RGBA':
        # Handle transparent images
        background = Image.new('RGB', image.size, (255, 255, 255))
        background.paste(image, mask=image.split()[3])
        return background
    elif image.mode == 'LA':
        # Grayscale with alpha
        background = Image.new('RGB', image.size, (255, 255, 255))
        background.paste(image, mask=image.split()[1])
        return background
    elif image.mode == 'P':
        # Palette mode
        return image.convert('RGB')
    elif image.mode == 'CMYK':
        # CMYK to RGB
        return image.convert('RGB')
    elif image.mode == '1':
        # Binary/Black and white
        return image.convert('RGB')
    elif image.mode == 'L':
        # Grayscale to RGB
        rgb_image = Image.new('RGB', image.size)
        rgb_image.paste(image)
        return rgb_image
    else:
        # For any other mode, convert directly
        return image.convert('RGB')

def preprocess_image(image_path, target_size=(224, 224)):
    """
    Preprocess the input image for model prediction.
    - Load image (handles all formats)
    - Convert to RGB if needed
    - Resize to target_size
    - Normalize pixel values to [0, 1]
    """
    # Load image using PIL first to handle all formats
    try:
        image = Image.open(image_path)
        image = convert_image_to_rgb(image)
    except Exception as e:
        raise ValueError(f"Could not load image from {image_path}: {e}")

    # Convert to OpenCV format for processing
    image_array = np.array(image)
    image_array = cv2.cvtColor(image_array, cv2.COLOR_RGB2BGR)

    # Resize
    image_array = cv2.resize(image_array, target_size)

    # Convert to array and normalize
    image_array = img_to_array(image_array)
    image_array = image_array / 255.0

    # Add batch dimension
    image_array = np.expand_dims(image_array, axis=0)

    return image_array

def get_class_names():
    """
    Return the list of class names (disease types).
    This should match the training data classes.
    """
    # Placeholder: Replace with actual class names from your dataset
    return [
        'Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy',
        'Blueberry___healthy', 'Cherry_(including_sour)___Powdery_mildew', 'Cherry_(including_sour)___healthy',
        'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot', 'Corn_(maize)___Common_rust_',
        'Corn_(maize)___Northern_Leaf_Blight', 'Corn_(maize)___healthy', 'Grape___Black_rot',
        'Grape___Esca_(Black_Measles)', 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 'Grape___healthy',
        'Orange___Haunglongbing_(Citrus_greening)', 'Peach___Bacterial_spot', 'Peach___healthy',
        'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy', 'Potato___Early_blight',
        'Potato___Late_blight', 'Potato___healthy', 'Raspberry___healthy', 'Soybean___healthy',
        'Squash___Powdery_mildew', 'Strawberry___Leaf_scorch', 'Strawberry___healthy',
        'Tomato___Bacterial_spot', 'Tomato___Early_blight', 'Tomato___Late_blight',
        'Tomato___Leaf_Mold', 'Tomato___Septoria_leaf_spot', 'Tomato___Spider_mites Two-spotted_spider_mite',
        'Tomato___Target_Spot', 'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus',
        'Tomato___healthy'
    ]

def get_treatment_recommendations():
    """
    Dictionary of disease to treatment recommendations.
    """
    return {
        'Apple___Apple_scab': {
            'organic': 'Remove infected leaves and fruit. Apply neem oil spray.',
            'chemical': 'Use fungicides like captan or myclobutanil.'
        },
        'Apple___Black_rot': {
            'organic': 'Prune infected branches. Improve air circulation.',
            'chemical': 'Apply copper fungicide.'
        },
        'Apple___Cedar_apple_rust': {
            'organic': 'Remove nearby cedar trees if possible. Use resistant varieties.',
            'chemical': 'Fungicides like triadimefon.'
        },
        'Apple___healthy': {
            'organic': 'No treatment needed. Maintain good care.',
            'chemical': 'No treatment needed.'
        },
        # Add more as needed. For brevity, only a few are shown.
        # In a real project, cover all classes.
        'default': {
            'organic': 'Consult local extension service for organic options.',
            'chemical': 'Use appropriate fungicide or pesticide based on diagnosis.'
        }
    }

def get_severity(confidence):
    """
    Determine severity based on confidence score.
    """
    if confidence > 0.85:
        return 'Mild', 'green'
    elif 0.6 <= confidence <= 0.85:
        return 'Medium', 'yellow'
    else:
        return 'Severe', 'red'