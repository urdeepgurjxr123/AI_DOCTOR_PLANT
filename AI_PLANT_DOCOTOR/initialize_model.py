"""
Script to initialize and save a pre-trained model.
This creates a dummy trained model so the app can run without training.
"""
import os
from model import build_model

def initialize_model():
    """
    Build and save the model without training.
    This is useful for testing the app without a full dataset.
    """
    model_path = 'models/best_model.h5'
    
    # Create models directory if it doesn't exist
    os.makedirs('models', exist_ok=True)
    
    # Build the model
    print("Building model...")
    model = build_model(num_classes=38)
    
    # Save the model
    print(f"Saving model to {model_path}...")
    model.save(model_path)
    
    print("✅ Model initialized and saved successfully!")
    print(f"Model saved at: {os.path.abspath(model_path)}")

if __name__ == "__main__":
    initialize_model()
