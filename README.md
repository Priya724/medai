# 🩺 MedAI – AI Health Assistant

**Team:** AI Hackers  

MedAI is an AI-powered healthcare assistant that helps users:

- Check symptoms using a Large Language Model (LLM)  
- Detect pneumonia from chest X-rays using a PyTorch CNN  
- Receive mental health support via a safe chatbot  

This project is built for hackathons, prototypes, and demos.

---

## 🚀 Features

- **Symptom Checker:** Analyze user-reported symptoms with LLM  
- **Pneumonia Detection:** Detect anomalies from chest X-rays  
- **Mental Health Chatbot:** Provide emotionally supportive conversation  
- **Frontend + Backend:** Streamlit UI + FastAPI backend  
- **ML Models:** PyTorch-based image model and GPT-4o-mini  

---

## 🧰 Tech Stack

- Frontend: Streamlit  
- Backend: FastAPI  
- ML Models: PyTorch, TorchVision  
- LLM: OpenAI GPT-4o-mini  
- Deployment: Railway / Render / PythonAnywhere  

---

## 🔧 How to Run Locally

### 1️⃣ Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn app:app --reload --host 0.0.0.0 --port 8000

2️⃣ Frontend
cd frontend
pip install -r requirements.txt
streamlit run app.py

⚠️ Disclaimer

This project is not a medical device and does not provide medical advice.
Always consult a licensed healthcare professional for real medical concerns.

💡 Future Scope

Multi-disease X-ray detection (TB, COVID, etc.)

Integration with wearable health devices

Voice-based symptom triage

Offline edge deployment

📱 Demo & Poster

Check /assets/poster.png for QR code and live demo.
