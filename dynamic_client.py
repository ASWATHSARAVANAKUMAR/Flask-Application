import requests

BASE = "http://127.0.0.1:8080"


username = input("Enter username: ")
password = input("Enter password: ")

login_resp = requests.post(
    f"{BASE}/login",
    json={"username": username, "password": password}
)

if login_resp.status_code != 200:
    print("Login failed:", login_resp.json())
    exit()

token = login_resp.json().get("access_token")
print("\nLogin successful. Token received.\n")

headers = {
    "Authorization": f"Bearer {token}"
}


operation = input("Enter operation (add/sub/mul/div/sqrt/pow/lcm/hcf/floor/factorial): ").strip()

a = input("Enter value for A: ")

b = None
if operation not in ["sqrt", "floor", "factorial"]:
    b = input("Enter value for B: ")


payload = {"operation": operation, "a": a}
if b is not None:
    payload["b"] = b

# Step 5: Send request to /calculate
resp = requests.post(f"{BASE}/calculate", json=payload, headers=headers)

print("\nStatus:", resp.status_code)

try:
    data = resp.json()
    print("Response JSON:", data)

    if "result" in data:
        print("Final Result:", data["result"])
    else:
        print("Error:", data.get("error"))

except ValueError:
    print("Server returned non-JSON response:")
    print(resp.text)