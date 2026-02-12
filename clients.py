import requests

URL = "http://127.0.0.1:8080/calculate"

operation = input("Operation (add/sub/mul/div/sqrt/pow/lcm/hcf/floor/factorial): ").strip()
a = input("a: ").strip()
b = input("b (leave blank if not needed): ").strip() or None

payload = {"operation": operation, "a": a}
if b is not None:
    payload["b"] = b

resp = requests.post(URL, json=payload, timeout=5)
print("Status code:", resp.status_code)
try:
    data = resp.json()
    print("Full JSON:", data)          
    if "result" in data:
        print("Result:", data["result"])
    else:
        print("Error:", data.get("error", "Unknown error"))
except ValueError:
    print("Raw Response:", resp.text)