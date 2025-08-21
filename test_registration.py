import requests

url = "http://localhost:5000/api/users/register"
data = {
    "name": "Test User",
    "email": "test@example.com",
    "password": "password123"
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response JSON:", response.json())
