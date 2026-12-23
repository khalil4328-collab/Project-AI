# Divorce Prediction Web App (Streamlit)

## آف لائن چلانے کا طریقہ
1. اس زپ فائل کو Extract کریں۔
2. اگر آپ کی ماڈل فائل (`divorce_prediction_model.pkl`) اس فولڈر میں پہلے سے موجود نہیں ہے، تو اسے اسی فولڈر میں پیسٹ کر دیں۔
3. ٹرمینل یا CMD میں اس فولڈر پر جا کر یہ کمانڈز چلائیں:
   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```

## GitHub اور Streamlit پر لائیو کرنے کا طریقہ
1. GitHub پر ایک نئی Public ریپوزٹری بنائیں۔
2. `app.py`, `requirements.txt`, `README.md` اور اپنی ماڈل فائل (`divorce_prediction_model.pkl`) اپ لوڈ کریں۔
3. https://share.streamlit.io پر جا کر GitHub سے لاگ اِن کریں، ریپوزٹری اور `app.py` منتخب کریں اور Deploy پر کلک کریں۔
