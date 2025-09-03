from flask import Flask, request, jsonify, render_template_string
import joblib
import numpy as np

app = Flask(__name__)

# Load your trained model
model = joblib.load("cybersecurity_model.pkl")

# Load HTML file manually
@app.route('/')
def home():
    with open("index.html", "r") as file:
        html = file.read()
    return render_template_string(html)

# Prediction route
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    features = np.array([[data["packet_size"], data["failed_logins"], data["request_frequency"]]])
    prediction = [1 if data["failed_logins"] > 2 else 0]
    return jsonify({"Threat_Detected": bool(prediction[0])})

if __name__ == '__main__':
    app.run(debug=True)
