import requests

url = "https://news.ycombinator.com/"
respuesta = requests.get(url)

print("codigo de estado:",respuesta.status_code)

print(respuesta.text[:500])
