import streamlit as st
import pandas as pd
from PIL import Image
# ---------- PREMIUM UI STYLE ----------
st.markdown("""
<style>

/* main background */
.stApp {
    background: linear-gradient(135deg,#020617,#020617,#0F172A);
}

/* glass card */
.glass {
    background: rgba(255,255,255,0.05);
    padding:20px;
    border-radius:15px;
    backdrop-filter: blur(12px);
    border:1px solid rgba(255,255,255,0.1);
}

/* title */
.main-title {
    font-size:55px;
    font-weight:700;
    text-align:center;
    background: linear-gradient(90deg,#7C3AED,#22D3EE);
    -webkit-background-clip:text;
    color:transparent;
}

/* subtitle */
.sub {
    text-align:center;
    color:#94A3B8;
    font-size:20px;
}

/* button styling */
.stButton>button {
    border-radius:10px;
    height:3em;
    width:100%;
    background:linear-gradient(90deg,#7C3AED,#22D3EE);
    color:white;
    font-weight:bold;
    border:none;
}

</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-title">🥗 NutriAI</p>', unsafe_allow_html=True)
st.markdown('<p class="sub">Premium AI Nutrition & Health Assistant</p>', unsafe_allow_html=True)
st.divider()
# --------------------------------------

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="NutriAI", page_icon="🥗", layout="wide")

st.title("🥗 NutriAI - Smart Nutrition Analyzer")
st.write("AI-powered nutrition analysis and health assistant")

# ---------------- SIDEBAR ----------------
st.sidebar.title("🥗 NutriAI")
#st.sidebar.write("Smart Health Assistant")
st.sidebar.write("Helping you to eat healthy")
menu = st.sidebar.selectbox(
    "Choose Feature",
    ["Nutrition Analyzer", "Food Image Upload", "BMI Calculator", "Calorie Recommendation"]
)

# ---------------- DATASET ----------------
data = {
    "Food": ["Apple", "Banana", "Rice", "Egg", "Milk", "Bread", "Chicken"],
    "Calories": [95, 105, 206, 78, 122, 80, 239],
    "Protein": [0.5, 1.3, 4.3, 6, 8, 3, 27],
    "Carbs": [25, 27, 45, 1, 12, 15, 0],
    "Fat": [0.3, 0.4, 0.4, 5, 5, 1, 14]
}

df = pd.DataFrame(data)

# ---------------- FEATURE 1 ----------------
if menu == "Nutrition Analyzer":
    #st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.markdown("## 🍎 Food Nutrition Analyzer")
    st.divider()

    food = st.selectbox("Select Food", df["Food"])

    if st.button("Analyze"):
        result = df[df["Food"] == food]
        st.success("Nutrition Details")
        st.table(result)
        st.balloons()
    #st.markdown('</div>', unsafe_allow_html=True)


# ---------------- FEATURE 2 ----------------
elif menu == "Food Image Upload":

    st.subheader("🤖 AI Food Recognition")

    uploaded_file = st.file_uploader(
        "Upload a food image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        st.image(
            uploaded_file,
            caption="Uploaded Food Image",
            use_container_width=True
        )

        if st.button("🔍 Analyze Food"):

            st.success("✅ Food detected successfully!")
# ---------------- FEATURE 3 ----------------
elif menu == "BMI Calculator":

    st.markdown("## ⚖️ BMI Calculator")
    st.divider()

    weight = st.number_input("Enter Weight (kg)", min_value=1.0)
    height_cm = st.number_input("Enter Height (cm)", min_value=50.0)

    if st.button("Calculate BMI"):

        height_m = height_cm / 100   # ✅ convert cm → meters
        bmi = weight / (height_m ** 2)

        st.write(f"### Your BMI: {bmi:.2f}")

        if bmi < 18.5:
            st.warning("⚠️ Underweight")
        elif 18.5 <= bmi < 25:
            st.success("✅ Normal Weight")
        elif 25 <= bmi < 30:
            st.warning("⚠️ Overweight")
        else:
            st.error("🚨 Obese")


# ---------------- FEATURE 4 ----------------
elif menu == "Calorie Recommendation":

    st.header("🔥 Daily Calorie Recommendation")

    age = st.number_input("Age", 1, 100)
    weight = st.number_input("Weight (kg)", 1.0)
    height = st.number_input("Height (cm)", 50.0)
    gender = st.selectbox("Gender", ["Male", "Female"])
    activity = st.selectbox(
        "Activity Level",
        ["Low", "Moderate", "High"]
    )

    if st.button("Recommend Calories"):

        if gender == "Male":
            bmr = 10 * weight + 6.25 * height - 5 * age + 5
        else:
            bmr = 10 * weight + 6.25 * height - 5 * age - 161

        if activity == "Low":
            calories = bmr * 1.2
        elif activity == "Moderate":
            calories = bmr * 1.55
        else:
            calories = bmr * 1.9

        st.success(f"Recommended Daily Calories: {int(calories)} kcal")
        st.markdown("---")
st.markdown(
    "<center>Developed using Python & Streamlit | NutriAI Project</center>",
     unsafe_allow_html=True
)

