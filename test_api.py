import requests

# URL of the Flask API
url = 'http://127.0.0.1:5000/predict'

# Sample input (must match model training features)
data = {
    "packet_size": 1500,
    "failed_logins": 3,
    "request_frequency": 250
}

# Send POST request with JSON data
response = requests.post(url, json=data)

# Show the result
print(response.json())
