import os
import cv2
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from tensorflow.keras.models import load_model
from sklearn.metrics import confusion_matrix

dataset_path = "dataset"
categories = ["fracture", "normal"]

data = []
labels = []

# Load images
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

# Load model
model = load_model("fracture_model.h5")

# Predict
predictions = model.predict(data)
predicted_labels = np.argmax(predictions, axis=1)

# Confusion matrix
cm = confusion_matrix(labels, predicted_labels)

# Plot graph
plt.figure(figsize=(6,5))
sns.heatmap(cm, annot=True, fmt="d",
            xticklabels=categories,
            yticklabels=categories,
            cmap="Blues")

plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix")

plt.show()