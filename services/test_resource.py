import requests

url = "http://127.0.0.1:8001/resource/db://leads"
resp = requests.get(url)
print("Status:", resp.status_code)
print("Response:", resp.json())