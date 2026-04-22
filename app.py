import streamlit as st
import numpy as np
import pickle
import time

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="ML Prediction Dashboard",
    page_icon="💡",
    layout="wide"
)

# -------------------- CUSTOM CSS --------------------
st.markdown("""
<style>

/* ----------- GLOBAL BACKGROUND ----------- */
.stApp {
    background: linear-gradient(135deg, #0f2027, #2c5364, #6a11cb, #ff758c);
    background-size: 400% 400%;
    animation: gradientBG 15s ease infinite;
    color: white;
}

/* Gradient Animation */
@keyframes gradientBG {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

/* ----------- GLASS CARD ----------- */
.glass-card {
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(10px);
    border-radius: 18px;
    padding: 25px;
    border: 1px solid rgba(255,255,255,0.2);
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    margin-bottom: 20px;
    transition: 0.3s;
}

.glass-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 40px rgba(0,0,0,0.5);
}

/* ----------- TITLE ----------- */
.main-title {
    text-align: center;
    font-size: 48px;
    font-weight: bold;
    color: white;
}

.subtitle {
    text-align: center;
    font-size: 18px;
    color: #e0e0e0;
    margin-bottom: 30px;
}

/* ----------- BUTTON ----------- */
div.stButton > button {
    background: linear-gradient(90deg, #ff758c, #ff7eb3);
    color: white;
    border: none;
    border-radius: 12px;
    height: 50px;
    font-size: 18px;
    width: 100%;
    transition: 0.3s;
}

div.stButton > button:hover {
    transform: scale(1.05);
    background: linear-gradient(90deg, #ff5f6d, #ffc371);
}

/* ----------- INPUT FIELDS ----------- */
input, .stSelectbox {
    border-radius: 10px !important;
}

/* ----------- FOOTER ----------- */
.footer {
    text-align: center;
    margin-top: 30px;
    color: #dddddd;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)

# -------------------- HEADER --------------------
st.markdown('<div class="main-title">💡 ML Prediction Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Smart Predictions using Machine Learning • Premium UI Experience</div>', unsafe_allow_html=True)

# -------------------- SIDEBAR --------------------
st.sidebar.title("📌 About App")
st.sidebar.write("""
This is a **Machine Learning Prediction Dashboard**.

### 🧾 Instructions:
1. Enter user details  
2. Click Predict  
3. View results instantly  

### ⚙️ Features:
- Clean UI  
- Fast Predictions  
- Responsive Design  

👨‍💻 Developer: You 🚀
""")

st.sidebar.markdown("---")
st.sidebar.info("💡 Replace dummy model with your trained ML model (.pkl)")

# -------------------- MODEL PLACEHOLDER --------------------
# Replace these with actual files
# model = pickle.load(open("model.pkl", "rb"))
# scaler = pickle.load(open("scaler.pkl", "rb"))

# -------------------- CARD 1: USER INPUT --------------------
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown("### 🧾 User Input Section")

col1, col2, col3 = st.columns(3)

with col1:
    age = st.number_input("👤 Age", min_value=18, max_value=100, value=25)
    experience = st.number_input("💼 Years of Experience", min_value=0, max_value=50, value=2)

with col2:
    salary = st.number_input("💰 Monthly Salary (₹)", min_value=1000, max_value=1000000, value=30000)
    education = st.selectbox("🎓 Education Level", ["High School", "Bachelor", "Master", "PhD"])

with col3:
    city = st.selectbox("🏙️ City Type", ["Urban", "Semi-Urban", "Rural"])
    employment_type = st.selectbox("🏢 Employment Type", ["Private", "Government", "Self-Employed"])

st.markdown('</div>', unsafe_allow_html=True)

# -------------------- CARD 2: PREDICTION --------------------
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown("### 🧠 Prediction Section")

predict = st.button("🚀 Predict")

st.markdown('</div>', unsafe_allow_html=True)

# -------------------- CARD 3: RESULT --------------------
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown("### 📊 Result Display")

if predict:
    with st.spinner("🔄 Running AI Model..."):
        time.sleep(2)

        # ----------- FEATURE ENCODING (DUMMY) -----------
        education_map = {"High School": 0, "Bachelor": 1, "Master": 2, "PhD": 3}
        city_map = {"Urban": 2, "Semi-Urban": 1, "Rural": 0}
        employment_map = {"Private": 0, "Government": 1, "Self-Employed": 2}

        input_data = np.array([[ 
            age,
            experience,
            salary,
            education_map[education],
            city_map[city],
            employment_map[employment_type]
        ]])

        # ----------- SCALING (OPTIONAL) -----------
        # input_scaled = scaler.transform(input_data)

        # ----------- PREDICTION (DUMMY LOGIC) -----------
        score = (age * 0.2) + (experience * 2) + (salary / 10000)

        if score > 50:
            prediction = "High Success Probability ✅"
            st.success(f"🔮 Prediction: {prediction}")
        else:
            prediction = "Low Success Probability ⚠️"
            st.info(f"📉 Prediction: {prediction}")

st.markdown('</div>', unsafe_allow_html=True)

# -------------------- FOOTER --------------------
st.markdown('<div class="footer">Made with ❤️ using Streamlit | Premium ML Dashboard</div>', unsafe_allow_html=True)