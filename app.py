# app.py
from flask import Flask, request, jsonify
from flask_jwt_extended import (
    JWTManager, create_access_token, jwt_required, get_jwt_identity, get_jwt
)
from datetime import timedelta
import os

# Import your math functions
from math_ops import add, sub, mul, div, sqrt, pow, lcm, hcf, floor, factorial

app = Flask(__name__)

# ---------------- JWT CONFIG ----------------
# In production, set a strong secret via env var:
#   setx JWT_SECRET_KEY "your-64-char-random-secret"  (Windows)
#   export JWT_SECRET_KEY="your-64-char-random-secret" (macOS/Linux)
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "dev-change-this-please")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=1)

jwt = JWTManager(app)

# ---------------- DUMMY USERS ----------------
USERS = {
    "aswath": {"password": "pass123", "role": "user"},
    "admin":  {"password": "admin123", "role": "admin"},
}

@app.get("/")
def index():
    return (
        "Calculator API is running. "
        "POST /login to get a token, then POST /calculate with Authorization: Bearer <token>."
    )

# ---------------- AUTH: LOGIN ----------------
@app.post("/login")
def login():
    """
    Request JSON: {"username":"aswath","password":"pass123"}
    Response JSON: {"access_token":"<JWT>"}
    """
    data = request.get_json(silent=True) or {}
    username = (data.get("username") or "").strip()
    password = (data.get("password") or "").strip()

    user = USERS.get(username)
    if not user or user["password"] != password:
        return jsonify({"error": "Invalid credentials"}), 401

    # IMPORTANT: identity must be a STRING (fixes "Subject must be a string")
    access_token = create_access_token(
        identity=username,
        additional_claims={"role": user["role"]}  # add extra claims as needed
    )
    return jsonify({"access_token": access_token}), 200

# ------------- PROTECTED: CALCULATE ----------
@app.post("/calculate")
@jwt_required()  # <-- Protects this endpoint
def calculate():
    """
    Requires Authorization header: Bearer <token>
    Request JSON: {"operation":"add","a":1,"b":2}
    """
    # who called (string, the username we used as identity)
    caller = get_jwt_identity()
    claims = get_jwt()         # all JWT claims (e.g., role if needed)

    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Send JSON body"}), 400

    operation = data.get("operation")
    a = data.get("a")
    b = data.get("b")

    if operation is None or a is None:
        return jsonify({"error": "Operation and 'a' are required"}), 400

    try:
        a = float(a)
        if b is not None:
            b = float(b)
    except (TypeError, ValueError):
        return jsonify({"error": "Inputs must be numbers"}), 400

    try:
        if operation == "add":
            result = add(a, b)
        elif operation == "sub":
            result = sub(a, b)
        elif operation == "mul":
            result = mul(a, b)
        elif operation == "div":
            result = div(a, b)
        elif operation == "sqrt":
            result = sqrt(a)
        elif operation == "pow":
            result = pow(a, b)
        elif operation == "lcm":
            result = lcm(int(a), int(b))
        elif operation == "hcf":
            result = hcf(int(a), int(b))
        elif operation == "floor":
            result = floor(a)
        elif operation == "factorial":
            result = factorial(int(a))
        else:
            return jsonify({"error": "Unknown operation"}), 400
    except ZeroDivisionError as e:
        return jsonify({"error": str(e)}), 400
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {e}"}), 500

    return jsonify({
        "operation": operation,
        "result": result,
        "by": caller           # who invoked this operation
    }), 200


if __name__ == "__main__":
    # Ensure your client uses the SAME port
    app.run(port=8080, debug=True)