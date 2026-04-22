import streamlit as st
import pandas as pd

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="Smart Prediction Dashboard",
    page_icon="📊",
    layout="wide"
)

# ------------------ CUSTOM CSS ------------------
st.markdown("""
    <style>
    body {
        background-color: #F9FAFB;
    }
    .main-title {
        font-size: 40px;
        font-weight: 700;
        color: #1F3C88;
        text-align: center;
    }
    .sub-title {
        font-size: 18px;
        color: #555;
        text-align: center;
        margin-bottom: 30px;
    }
    .card {
        background-color: #FFFFFF;
        padding: 25px;
        border-radius: 12px;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.08);
        margin-bottom: 20px;
    }
    .highlight {
        color: #F4D35E;
        font-weight: 600;
    }
    </style>
""", unsafe_allow_html=True)

# ------------------ HEADER ------------------
st.markdown("<div class='main-title'>Smart Prediction Dashboard</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Modern • Clean • Professional UI</div>", unsafe_allow_html=True)

# ------------------ LAYOUT ------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("📌 Input Features")
    feature_1 = st.number_input("Feature 1", min_value=0.0)
    feature_2 = st.number_input("Feature 2", min_value=0.0)
    feature_3 = st.number_input("Feature 3", min_value=0.0)
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("⚙️ Model Details")
    st.write("**Model Name:** Ridge Regression")
    st.write("**Version:** 1.0")
    st.write("**Status:** Active ✅")
    st.markdown("</div>", unsafe_allow_html=True)

with col3:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🎯 Prediction")
    if st.button("Predict"):
        prediction = feature_1 + feature_2 + feature_3  # dummy logic
        st.success(f"Predicted Value: {prediction}")
    st.markdown("</div>", unsafe_allow_html=True)

# ------------------ TABLE SECTION ------------------
st.markdown("### 📋 Prediction Summary Table")

data = {
    "Feature Name": ["Feature 1", "Feature 2", "Feature 3"],
    "Input Value": [feature_1, feature_2, feature_3],
    "Description": ["Primary Input", "Secondary Input", "Additional Input"],
    "Status": ["✔️ Valid", "✔️ Valid", "✔️ Valid"]
}

df = pd.DataFrame(data)

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

# ------------------ FOOTER ------------------
st.markdown(
    "<p style='text-align:center; color:#777;'>Designed with ❤️ using Streamlit</p>",
    unsafe_allow_html=True
)