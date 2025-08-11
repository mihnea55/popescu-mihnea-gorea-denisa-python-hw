import requests

# Adresa serverului local
URL = "http://127.0.0.1:8000/compute"

# Exemplu de payload JSON valid
payload = {
    "operation": "fib",  # poți schimba cu "pow" sau "fact"
    "args": [10]         # ex: [2, 3] pentru pow, [5] pentru fact
}

# Trimite cererea POST
response = requests.post(URL, json=payload)

# Afișează răspunsul
print("Status code:", response.status_code)
print("Response JSON:", response.json())
