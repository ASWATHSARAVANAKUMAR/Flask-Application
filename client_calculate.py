# client_calculate.py
import requests

BASE = "http://127.0.0.1:8080"
TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJmcmVzaCI6ZmFsc2UsImlhdCI6MTc3MDgwMTE0MSwianRpIjoiY2UxN2I2YzctOTFiNy00N2NkLTlmNzgtMDM4NDRlYzk3NThkIiwidHlwZSI6ImFjY2VzcyIsInN1YiI6ImFzd2F0aCIsIm5iZiI6MTc3MDgwMTE0MSwiY3NyZiI6ImI5Nzc0ZGI2LWQxZTktNDE5Zi1hZDc2LTZkZTFkOTdjMjA4YiIsImV4cCI6MTc3MDgwNDc0MSwicm9sZSI6InVzZXIifQ.wt9QmZxDxs24E5yvAcFGfeJjBSPD_QO2zZxuTCva6BE"

headers = {"Authorization": f"Bearer {TOKEN}"}

payload = {"operation": "add", "a": 10, "b": 5}
resp = requests.post(f"{BASE}/calculate", json=payload, headers=headers)
print("Status:", resp.status_code)
print("JSON:", resp.json())