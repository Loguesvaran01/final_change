import os
import cv2
import numpy as np
from sklearn.model_selection import train_test_split
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense
from tensorflow.keras.utils import to_categorical

# Dataset path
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

data = np.array(data)/255.0
labels = np.array(labels)

# reshape
data = data.reshape(data.shape[0],128,128,1)

labels = to_categorical(labels)

# train test split
X_train, X_test, y_train, y_test = train_test_split(
    data, labels, test_size=0.2, random_state=42
)

# CNN MODEL
model = Sequential()

model.add(Conv2D(32,(3,3),activation='relu',input_shape=(128,128,1)))
model.add(MaxPooling2D((2,2)))

model.add(Conv2D(64,(3,3),activation='relu'))
model.add(MaxPooling2D((2,2)))

model.add(Flatten())

model.add(Dense(128,activation='relu'))
model.add(Dense(2,activation='softmax'))

model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

# Train model
model.fit(X_train,y_train,epochs=5,batch_size=32)

# Evaluate
loss,accuracy = model.evaluate(X_test,y_test)

print("Test Accuracy:",accuracy)

# Save model
model.save("fracture_model.h5")

print("Model saved successfully")