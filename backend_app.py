from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from transformers import pipeline
from openai import OpenAI
from PIL import Image
import torch
import torchvision.transforms as T
from torchvision import models

app = FastAPI()

# ----------------------------- #
# 1. SYMPTOM CHECKER (LLM)
# ----------------------------- #

client = OpenAI(api_key="YOUR_API_KEY")

class SymptomRequest(BaseModel):
    symptoms: str

def symptom_checker(symptoms):
    prompt = f"""
You are a medical triage assistant. A user reports the following symptoms:

{symptoms}

Provide:
1. Possible causes (top 3)
2. Severity level (Low / Medium / High)
3. When to seek a doctor
4. Home care suggestions

Do NOT give a diagnosis.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message["content"]


@app.post("/symptom-check")
def check_symptoms(req: SymptomRequest):
    return {"result": symptom_checker(req.symptoms)}

# ----------------------------- #
# 2. PNEUMONIA IMAGE DETECTION
# ----------------------------- #

transform = T.Compose([
    T.Resize((224, 224)),
    T.ToTensor(),
    T.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

# Loading a pretrained pneumonia classifier from HF
model = torch.hub.load(
    'nateraw/pneumonia-xray-classifier',
    'pneumonia_xray_classifier',
    pretrained=True
)
model.eval()

def predict_xray(file):
    img = Image.open(file).convert("RGB")
    img = transform(img).unsqueeze(0)

    with torch.no_grad():
        out = model(img)
        pred = torch.argmax(out, dim=1).item()

    return "Pneumonia Detected" if pred == 1 else "Normal"


@app.post("/analyze-xray")
async def analyze_xray(image: UploadFile = File(...)):
    result = predict_xray(image.file)
    return {"result": result}

# ----------------------------- #
# 3. MENTAL HEALTH CHATBOT
# ----------------------------- #

class ChatMessage(BaseModel):
    text: str

def mental_chat(message):
    prompt = f"""
You are a safe, empathetic mental health support companion.

User says: {message}

Respond with:
- Empathy  
- Supportive language  
- Encourage self-care  
- Suggest professional help if the user mentions harm  

Avoid giving medical / diagnostic advice.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message["content"]


@app.post("/mental-chat")
def mh_chat(req: ChatMessage):
    return {"response": mental_chat(req.text)}
