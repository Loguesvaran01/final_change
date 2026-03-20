from fastapi import FastAPI, UploadFile, File
import numpy as np
import cv2
from tensorflow.keras.models import load_model
from PIL import Image
import io

app = FastAPI()

model = load_model("fracture_model.h5")

@app.get("/")
def home():
    return {"message": "Bone Fracture Detection API"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    contents = await file.read()
    image = Image.open(io.BytesIO(contents)).convert("L")
    image = np.array(image)

    image = cv2.resize(image,(128,128))
    image = image/255.0
    image = image.reshape(1,128,128,1)

    prediction = model.predict(image)

    if prediction[0][0] > prediction[0][1]:
        result = "FRACTURE"
    else:
        result = "NORMAL"

    return {"prediction": result}