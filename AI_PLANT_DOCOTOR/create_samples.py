"""
Script to generate sample plant leaf images for testing.
"""
import os
import numpy as np
from PIL import Image
import random

def create_sample_images():
    """
    Create sample leaf images for testing the app.
    """
    # Create dataset directory if needed
    os.makedirs('sample_images', exist_ok=True)
    
    # Generate 5 sample images
    for i in range(5):
        # Create a random leaf-like image (224x224 RGB)
        image = np.zeros((224, 224, 3), dtype=np.uint8)
        
        # Add green color (simulating a leaf)
        image[:, :, 1] = np.random.randint(100, 180, (224, 224))  # Green channel
        image[:, :, 0] = np.random.randint(50, 120, (224, 224))   # Blue channel
        image[:, :, 2] = np.random.randint(30, 80, (224, 224))    # Red channel
        
        # Add some texture/patterns
        x = np.linspace(-1, 1, 224)
        y = np.linspace(-1, 1, 224)
        xx, yy = np.meshgrid(x, y)
        
        # Create leaf-like pattern
        pattern = np.sin(xx * 5) * np.cos(yy * 5)
        pattern = (pattern + 1) / 2 * 100
        
        image[:, :, 1] = np.clip(image[:, :, 1] + pattern.astype(np.uint8), 0, 255)
        
        # Save image
        img = Image.fromarray(image)
        img.save(f'sample_images/sample_leaf_{i+1}.jpg')
        print(f"✅ Created sample_leaf_{i+1}.jpg")
    
    print("\n✅ Sample images created successfully!")
    print("You can now upload these images to test the app.")

if __name__ == "__main__":
    create_sample_images()
