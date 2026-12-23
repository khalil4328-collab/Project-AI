import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

st.set_page_config(page_title="Divorce Prediction App", layout="centered")

st.title("Divorce Prediction System")
st.write("یہ ایپ آپ کے تربیت یافتہ (trained) Logistic Regression ماڈل کو استعمال کر کے نتیجہ اخذ کرتی ہے۔")

MODEL_PATH = "divorce_prediction_model.pkl"
if not os.path.exists(MODEL_PATH):
    if os.path.exists("model.pkl"):
        MODEL_PATH = "model.pkl"
    else:
        st.error(f"ماڈل فائل '{MODEL_PATH}' نہیں ملی! براہ کرم اپنی ماڈل فائل اسی فولڈر میں رکھیں۔")
        st.stop()

@st.cache_resource
def load_model(path):
    return joblib.load(path)

model = load_model(MODEL_PATH)

st.subheader("سوالات (Q1 - Q54) کے جوابات درج کریں")
st.write("اسکیل: 0 (بالکل نہیں) سے 4 (مکمل طور پر)")

inputs = {}
cols = st.columns(3)
for i in range(1, 55):
    col_idx = (i - 1) % 3
    with cols[col_idx]:
        inputs[f"Q{i}"] = st.slider(f"Q{i}", min_value=0, max_value=4, value=2, key=f"Q{i}")

if st.button("پیشگوئی کریں (Predict)"):
    input_df = pd.DataFrame([inputs])
    prediction = model.predict(input_df)[0]
    proba = model.predict_proba(input_df)[0]
    
    st.markdown("---")
    if prediction == 1:
        st.error(f"نتیجہ: طلاق کا زیادہ امکان (Class 1) — اعتماد: {proba[1]*100:.2f}%")
    else:
        st.success(f"نتیجہ: رشتہ برقرار رہنے کا زیادہ امکان (Class 0) — اعتماد: {proba[0]*100:.2f}%")
