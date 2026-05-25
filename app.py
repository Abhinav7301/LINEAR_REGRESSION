import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("model.pkl", "rb"))

st.title("Teen Mental Health Prediction")

age = st.number_input("Age")
social_media = st.number_input("Daily Social Media Hours")
sleep = st.number_input("Sleep Hours")
stress = st.number_input("Stress Level")
anxiety = st.number_input("Anxiety Level")
addiction = st.number_input("Addiction Level")

if st.button("Predict"):

    input_data = np.array([[age, 1, social_media, 1,
                            sleep, 2, 3.5, 1.0,
                            1, stress, anxiety, addiction]])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("High Depression Risk")
    else:
        st.success("Low Depression Risk")
