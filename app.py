import streamlit as st
import pickle
import numpy as np

# ==========================
# PAGE CONFIG
# ==========================
st.set_page_config(
    page_title="Prediksi Diabetes",
    page_icon="🩺",
    layout="wide"
)

# ==========================
# CUSTOM CSS
# ==========================
st.markdown("""
<style>

/* Hide Streamlit default */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* Background */
.stApp {
    background: linear-gradient(135deg, #fff0f5, #ffe4ef);
}

/* Main box */
.main-container {
    padding: 30px;
}

/* Header card */
.header-card {
    background: white;
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    box-shadow: 0px 8px 20px rgba(255,105,180,0.15);
    margin-bottom: 25px;
}

/* Icon */
.icon-box {
    width: 80px;
    height: 80px;
    background: linear-gradient(135deg,#ff66b2,#ff3385);
    border-radius: 50%;
    margin: auto;
    display:flex;
    justify-content:center;
    align-items:center;
    font-size:35px;
}

/* Input card */
.input-card {
    background: white;
    padding: 25px;
    border-radius: 20px;
    box-shadow: 0px 8px 20px rgba(255,105,180,0.15);
}

/* Result card */
.result-card {
    background: white;
    padding: 25px;
    border-radius: 20px;
    box-shadow: 0px 8px 20px rgba(255,105,180,0.15);
    text-align:center;
}

/* Input */
.stNumberInput input {
    border: 2px solid #ffc0cb !important;
    border-radius: 10px !important;
}

/* Button */
.stButton > button {
    width: 100%;
    background: linear-gradient(90deg,#ff66b2,#ff3385);
    color: white;
    border: none;
    height: 50px;
    border-radius: 12px;
    font-size: 18px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# ==========================
# LOAD MODEL
# ==========================
@st.cache_resource
def load_model():
    return pickle.load(open("model_diabetes.pkl", "rb"))

model = load_model()

# ==========================
# HEADER
# ==========================
st.markdown('<div class="main-container">', unsafe_allow_html=True)

st.markdown("""
<div class="header-card">
    <div class="icon-box">🩺</div>
    <h1 style="color:#d63384;">Prediksi Diabetes</h1>
    <p>Masukkan data pasien untuk mengetahui hasil prediksi</p>
</div>
""", unsafe_allow_html=True)

# ==========================
# LAYOUT 2 KOLOM
# ==========================
col1, col2 = st.columns([2,1])

with col1:
    st.markdown('<div class="input-card">', unsafe_allow_html=True)

    st.subheader("📋 Data Pasien")

    c1, c2 = st.columns(2)

    with c1:
        kehamilan = st.number_input("🤰 Jumlah Kehamilan", min_value=0.0)
        glukosa = st.number_input("🩸 Kadar Glukosa", min_value=0.0)
        tekanan_darah = st.number_input("❤️ Tekanan Darah", min_value=0.0)
        ketebalan_kulit = st.number_input("🧬 Ketebalan Kulit", min_value=0.0)

    with c2:
        insulin = st.number_input("💉 Kadar Insulin", min_value=0.0)
        imt = st.number_input("⚖️ IMT", min_value=0.0)
        garis_keturunan = st.number_input("👨‍👩‍👧 Garis Keturunan", min_value=0.0)
        usia = st.number_input("📅 Usia", min_value=0.0)

    prediksi = st.button("🔍 Prediksi Sekarang")

    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="result-card">', unsafe_allow_html=True)

    st.subheader("📊 Hasil Prediksi")
    st.info("Masukkan data lalu klik tombol prediksi")

    if prediksi:
        data = np.array([[
            kehamilan,
            glukosa,
            tekanan_darah,
            ketebalan_kulit,
            insulin,
            imt,
            garis_keturunan,
            usia
        ]])

        prediction = model.predict(data)

        if prediction[0] == 1:
            st.error("🔴 POSITIF DIABETES")
            st.warning("Segera konsultasi ke dokter")
        else:
            st.success("🟢 NEGATIF DIABETES")
            st.info("Tetap jaga pola hidup sehat")

    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
