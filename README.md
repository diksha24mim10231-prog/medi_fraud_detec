# 🏥 Medical Fraud Detection System

A dataset-driven system to detect potential medical billing fraud using Python and Streamlit.

---

## 📌 Overview

This project analyzes hospital billing data to identify fraudulent or suspicious charges.  
It reduces manual effort by automatically retrieving standard values (CGHS Rate and State Average) from a dataset and applying rule-based fraud detection.

---

## 🚀 Features

- 🔹 User inputs Surgery and Billed Amount  
- 🔹 Auto-fill of CGHS Rate and State Average using nearest value matching  
- 🔹 Fraud classification:
  - Fraud 🚨
  - Suspicious ⚠
  - Normal ✅  
- 🔹 Interactive UI using Streamlit  
- 🔹 Dataset-based processing  

---

## 🧠 How It Works

1. User enters Surgery and Billed Amount  
2. Dataset is loaded from Excel  
3. Data is filtered based on Surgery  
4. Closest billed amount is found  
5. CGHS Rate and State Average are auto-filled  
6. Fraud detection logic is applied  
7. Result is displayed  

---

## 🛠️ Tech Stack

- Python  
- Pandas  
- Streamlit  
- Excel Dataset  

---

## 📁 Project Structure


##  screenshots are attached
![alt text](<Screenshot 2026-03-27 205634.png>)
![alt text](<Screenshot 2026-03-27 205701.png>)
![alt text](<Screenshot 2026-03-27 205728.png>)
![alt text](<Screenshot 2026-03-27 205744.png>)