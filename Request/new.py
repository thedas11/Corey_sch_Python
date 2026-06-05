import requests

try:
    r = requests.get('https://httpbin.org/delay/2', timeout=3)
    print(r)
    print(r.json())
except requests.exceptions.Timeout:
    print("Server took too long, try again later")
except requests.exceptions.ConnectionError:
    print("No internet / server unreachable")