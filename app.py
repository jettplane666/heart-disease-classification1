import streamlit as st
import pandas as pd
import joblib
import numpy as np

# Load model
model = joblib.load('heart_model.pkl')

st.title("🩺 Aplikasi Prediksi Penyakit Jantung")
st.write("Masukkan data klinis pasien untuk melihat hasil prediksi.")

# Buat form input
with st.form("main_form"):
    age = st.number_input("Usia", 1, 100, 45)
    sex = st.selectbox("Jenis Kelamin", [1, 0], format_func=lambda x: "Pria" if x==1 else "Wanita")
    cp = st.selectbox("Tipe Nyeri Dada (CP)", [1, 2, 3, 4])
    trestbps = st.number_input("Tekanan Darah (mm Hg)", 80, 200, 120)
    chol = st.number_input("Kolesterol", 100, 500, 200)
    fbs = st.selectbox("Gula Darah > 120 mg/dl", [0, 1])
    restecg = st.selectbox("Hasil EKG Istirahat", [0, 1, 2])
    thalach = st.number_input("Detak Jantung Maksimal", 50, 220, 150)
    exang = st.selectbox("Angina karena Olahraga", [0, 1])
    oldpeak = st.number_input("ST Depression", 0.0, 6.0, 0.0)
    slope = st.selectbox("Slope ST Segment", [1, 2, 3])
    ca = st.selectbox("Jumlah Pembuluh Darah Utama", [0, 1, 2, 3])
    thal = st.selectbox("Thalassemia", [3, 6, 7])
    
    submit = st.form_submit_button("Prediksi")

if submit:
    data = np.array([[age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]])
    prediction = model.predict(data)
    
    if prediction[0] == 1:
        st.error("Hasil: Terindikasi Penyakit Jantung")
    else:
        st.success("Hasil: Tidak Terindikasi Penyakit Jantung")
