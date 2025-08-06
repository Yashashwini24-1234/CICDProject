import streamlit as st
import requests
st.title(" :mortar_board: Student Pass/Fail Predictor")
st.write("Enter marks for 3 subjects to predict whether the student will pass or fail.")

mark1= st.number_input("Marks for Maths", min_value=0, max_value=100)
mark2= st.number_input("Marks for Science", min_value=0, max_value=100)
mark3= st.number_input("Marks for English", min_value=0, max_value=100)
features = [mark1, mark2, mark3]

if st.button("Predict"):
    response = requests.post('http://127.0.0.1:8000/predict', json={"features": features})
    if response.status_code == 200:
        prediction = response.json().get("prediction")
        st.write(f"The model prediction is: {'pass' if prediction == 1 else 'fail'}")
    else:
        print("prediction error")