import os
import cv2
import numpy as np
from tensorflow.keras.models import load_model
from sklearn.metrics import confusion_matrix, classification_report

dataset_path = "dataset"
categories = ["fracture", "normal"]

data = []
labels = []

for category in categories:
    path = os.path.join(dataset_path, category)
    class_label = categories.index(category)

    for img in os.listdir(path):
        img_path = os.path.join(path, img)

        image = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        image = cv2.resize(image, (128,128))

        data.append(image)
        labels.append(class_label)

data = np.array(data) / 255.0
data = data.reshape(data.shape[0],128,128,1)

labels = np.array(labels)

model = load_model("fracture_model.h5")

predictions = model.predict(data)

predicted_labels = np.argmax(predictions, axis=1)

cm = confusion_matrix(labels, predicted_labels)

print("Confusion Matrix:")
print(cm)

print("\nClassification Report:")
print(classification_report(labels, predicted_labels, target_names=categories))