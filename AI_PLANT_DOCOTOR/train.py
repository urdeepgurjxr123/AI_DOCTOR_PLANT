import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping
from model import build_model
from utils import get_class_names

def train_model():
    """
    Train the model using the dataset.
    """
    # Paths
    train_dir = 'dataset/train'
    test_dir = 'dataset/test'
    model_save_path = 'models/best_model.h5'

    # Check if dataset exists
    if not os.path.exists(train_dir) or not os.listdir(train_dir):
        print("Training dataset not found. Please place images in dataset/train/")
        return

    # Parameters
    img_size = (224, 224)
    batch_size = 32
    epochs = 20
    num_classes = len(get_class_names())

    # Data generators
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.2,
        zoom_range=0.2,
        horizontal_flip=True,
        fill_mode='nearest'
    )

    test_datagen = ImageDataGenerator(rescale=1./255)

    train_generator = train_datagen.flow_from_directory(
        train_dir,
        target_size=img_size,
        batch_size=batch_size,
        class_mode='categorical'
    )

    validation_generator = test_datagen.flow_from_directory(
        test_dir,
        target_size=img_size,
        batch_size=batch_size,
        class_mode='categorical'
    )

    # Build model
    model = build_model(num_classes)

    # Callbacks
    checkpoint = ModelCheckpoint(model_save_path, monitor='val_accuracy', save_best_only=True, mode='max')
    early_stop = EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True)

    # Train
    history = model.fit(
        train_generator,
        epochs=epochs,
        validation_data=validation_generator,
        callbacks=[checkpoint, early_stop]
    )

    print("Training completed. Best model saved to", model_save_path)

if __name__ == "__main__":
    train_model()