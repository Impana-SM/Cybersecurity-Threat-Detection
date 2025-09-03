# 🛡️ AI-Powered Cybersecurity Threat Detection System

This project is a beginner-friendly implementation of a machine learning-based cybersecurity threat detector. It uses a **Random Forest Classifier** trained on simulated network data to predict whether a given input represents a potential **cyber threat**.

---

## 🚀 Project Overview

🔍 This system detects cyber threats based on:
- 📦 **Packet Size**
- ❌ **Failed Logins**
- 🔁 **Request Frequency**

👨‍💻 The model is deployed using a **Flask API**, and users can interact with it via a clean **HTML frontend**.

---

## 📁 Project Structure


---Cybersecurity_Project/
├── app.py # Flask backend API
├── index.html # Frontend form
├── test_api.py # Script to test API
├── cybersecurity_model.pkl # Trained machine learning model
├── CICIDS2017_sample.csv # Sample dataset (5 rows)
├── train_model.ipynb # Model training notebook
├── data_preprocessing.ipynb# Data preparation notebook
├── README.md # Project description

## 🔧 How to Run the Project Locally

### ✅ 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Cybersecurity-Threat-Detection.git
cd Cybersecurity-Threat-Detection
Install Required Libraries

  pip install flask requests scikit-learn numpy pandas
Run the Flask Server 

  python app.py

  vist this site
  http://127.0.0.1:5000

Enter values in the HTML form:

Packet Size

Failed Logins

Request Frequency

Get real-time response:
"🚨 Threat Detected!" or "✅ No Threat Detected."
Features
✅ Real-time prediction using trained ML model

✅ Simple HTML front-end

✅ Python + Flask API

✅ Easy to run locally

🔮 Future Improvements
Train on full CICIDS2017 dataset (thousands of rows)

Add interactive charts (e.g. detection trends)

Deploy to cloud (Render, Railway, Replit)

Add user authentication and logging


Built By
Impana S M


License
This project is licensed under the MIT License — feel free to use and build upon it.



