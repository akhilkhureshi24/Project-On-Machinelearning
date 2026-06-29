import streamlit as st  # type: ignore[import]
import joblib  # type: ignore[import]
model=joblib.load("model.pk1")
scaler=joblib.load("scaler.pk1")
st.title("CREDIT CARD FRAUD DETECTION")
inputs = [st.number_input(f"enter amount {i+1}", key=f"amount_{i+1}") for i in range(30)]

if st.button("PREDICT"):
    result = model.predict(scaler.transform([inputs]))
    st.write(result)

