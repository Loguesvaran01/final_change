import cv2
import numpy as np
from tensorflow.keras.models import load_model

# Load trained model
model = load_model("fracture_model.h5")

# Ask user to enter image path
image_path = input("Enter image path (example: dataset/fracture/10-rotated1.jpg): ")

print("Reading image...")

# Read image
image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

# Resize image
image = cv2.resize(image, (128, 128))

# Normalize
image = image / 255.0

# Reshape for model
image = image.reshape(1, 128, 128, 1)

print("Predicting...")

# Prediction
prediction = model.predict(image)

# Result
if prediction[0][0] > prediction[0][1]:
    print("Prediction: FRACTURE")
else:
    print("Prediction: NORMAL")