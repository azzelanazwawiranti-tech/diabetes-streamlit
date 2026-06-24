import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open('model_diabetes.pkl', 'rb'))

# Judul aplikasi
st.title("🩺 Prediksi Diabetes")
st.write("Masukkan data pasien untuk mengetahui prediksi diabetes.")

# Input pengguna
kehamilan = st.number_input("Jumlah Kehamilan", min_value=0.0)
glukosa = st.number_input("Kadar Glukosa", min_value=0.0)
tekanan_darah = st.number_input("Tekanan Darah", min_value=0.0)
ketebalan_kulit = st.number_input("Ketebalan Kulit", min_value=0.0)
insulin = st.number_input("Kadar Insulin", min_value=0.0)
imt = st.number_input("Indeks Massa Tubuh (IMT)", min_value=0.0)
garis_keturunan = st.number_input("Garis Keturunan Diabetes", min_value=0.0)
usia = st.number_input("Usia", min_value=0.0)

# Tombol prediksi
if st.button("Prediksi"):
    
    data = np.array([[kehamilan,
                      glukosa,
                      tekanan_darah,
                      ketebalan_kulit,
                      insulin,
                      imt,
                      garis_keturunan,
                      usia]])

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("🔴 POSITIF DIABETES")
    else:
        st.success("🟢 NEGATIF DIABETES")