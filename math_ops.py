import math

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

def sqrt(a):
    return math.sqrt(a)

def pow(a, b):
    return math.pow(a, b)

def lcm(a, b):
    return math.lcm(a, b)

def hcf(a, b):
    return math.gcd(a, b)

def floor(a):
    return math.floor(a)

def factorial(a):
    return math.factorial(a)