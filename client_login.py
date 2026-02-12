import requests

BASE = "http://127.0.0.1:8080"

resp = requests.post(f"{BASE}/login", json={"username": "aswath", "password": "pass123"})
print("Status:", resp.status_code)
print("JSON:", resp.json())

token = resp.json().get("access_token")
print("Access Token:", token)