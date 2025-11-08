import streamlit as st
import pandas as pd
import numpy as np
import joblib
lr=joblib.load(r"C:\Users\bhaba\Downloads\Student Performance.pkl")
st.title("Student Performance Prediction")
HoursStudied=st.selectbox("How many Hours Studies",range(1,10))
PreviousScores=st.selectbox("Previous Score",[50,60,65,70,80,90])
ExtracurricularActivities=st.selectbox("Extracurricular Activities",['Yes','No'])
SleepHours=st.selectbox("How many Sleep Hours",range(1,11))
SampleQuestionPapersPracticed=st.selectbox("How many Sample Question Papers Practiced",range(1,11))

ExtracurricularActivities = 1 if ExtracurricularActivities == 'Yes' else 0
if st.button("Predict Performance Percentage"):
    features = np.array([[HoursStudied, PreviousScores, ExtracurricularActivities, SleepHours, SampleQuestionPapersPracticed]])
    prediction = lr.predict(features)
    predicted_percentage = round(float(prediction[0]), 2)
    st.success(f"The Student is expected to secure **{predicted_percentage}%** in the Performance Index.")