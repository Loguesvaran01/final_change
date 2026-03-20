import streamlit as st
import cv2
import numpy as np
from tensorflow.keras.models import load_model
from PIL import Image

model = load_model("fracture_model.h5")

st.set_page_config(page_title="Hospital Portal", layout="wide")

# session state login check
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# LOGIN PAGE
def login_page():
    st.title("🏥 Hospital Portal")
    st.subheader("Quantum-AI Bone Fracture Detection System")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Secure Login"):
        if username == "admin" and password == "1234":
            st.session_state.logged_in = True
            st.success("Login Successful")
            st.rerun()
        else:
            st.error("Invalid Login")


# DASHBOARD PAGE
def dashboard():

    st.title("🦴 AI Bone Fracture Detection System")

    uploaded_file = st.file_uploader("Upload X-ray Image", type=["jpg","png","jpeg"])

    if uploaded_file:

        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded X-ray", width=400)

        img = np.array(image.convert("L"))

        img_resized = cv2.resize(img,(128,128))
        img_norm = img_resized/255.0
        img_input = img_norm.reshape(1,128,128,1)

        if st.button("Predict"):

            prediction = model.predict(img_input)

            fracture_prob = float(prediction[0][0])
            normal_prob = float(prediction[0][1])

            probability = max(fracture_prob, normal_prob)*100

            if fracture_prob > normal_prob:
                result = "FRACTURE"
            else:
                result = "NORMAL"

            if probability < 40:
                severity = "Mild"
            elif probability < 70:
                severity = "Moderate"
            else:
                severity = "Severe"

            st.subheader(f"Prediction: {result}")
            st.write(f"Confidence: {probability:.2f}%")

            if result == "FRACTURE":
                st.write(f"Severity: {severity}")

            edges = cv2.Canny(img,50,150)
            lines = cv2.HoughLinesP(edges,1,np.pi/180,100,minLineLength=50,maxLineGap=10)

            highlight = cv2.cvtColor(img,cv2.COLOR_GRAY2BGR)

            if lines is not None:
                for line in lines:
                    x1,y1,x2,y2 = line[0]
                    cv2.line(highlight,(x1,y1),(x2,y2),(0,0,255),2)

            st.image(highlight, caption="Detected Crack Lines")


# ROUTER
if st.session_state.logged_in:
    dashboard()
else:
    login_page()