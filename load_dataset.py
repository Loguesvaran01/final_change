import os
import cv2
import numpy as np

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
        image = cv2.resize(image, (224, 224))
        data.append(image)
        labels.append(class_label)

data = np.array(data)
labels = np.array(labels)

print("Total Images Loaded:", len(data))
print("Labels Shape:", labels.shape)