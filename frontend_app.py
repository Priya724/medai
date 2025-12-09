import streamlit as st
import requests

BACKEND = "http://localhost:8000"

st.set_page_config(page_title="MedAI Health Assistant", layout="centered")

st.title("🩺 MedAI – AI Health Assistant")

choice = st.sidebar.selectbox(
    "Choose a Service",
    ["Symptom Checker", "Pneumonia X-ray Detection", "Mental Health Chat"]
)

# ----------------------------- #
# SYMPTOM CHECKER
# ----------------------------- #
if choice == "Symptom Checker":
    st.header("🤒 Symptom Checker")

    symptoms = st.text_area("Describe your symptoms:", height=150)

    if st.button("Analyze"):
        response = requests.post(f"{BACKEND}/symptom-check", json={"symptoms": symptoms})
        st.write(response.json()["result"])


# ----------------------------- #
# PNEUMONIA X-RAY DETECTION
# ----------------------------- #
elif choice == "Pneumonia X-ray Detection":
    st.header("🫁 Pneumonia Detection from X-ray")

    img = st.file_uploader("Upload Chest X-ray Image", type=["jpg", "jpeg", "png"])

    if img and st.button("Analyze"):
        files = {"image": img}
        res = requests.post(f"{BACKEND}/analyze-xray", files=files)
        st.success("Result: " + res.json()["result"])


# ----------------------------- #
# MENTAL HEALTH CHAT
# ----------------------------- #
else:
    st.header("💬 Mental Health Support Chat")

    message = st.text_area("How are you feeling?", height=150)

    if st.button("Send"):
        res = requests.post(f"{BACKEND}/mental-chat", json={"text": message})
        st.write(res.json()["response"])
