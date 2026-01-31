import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://news.ycombinator.com/"
response = requests.get(url)
soup = BeautifulSoup(response.content, "html.parser")

titulos = soup.select("spam.titleline a")

nombre = []
enlaces = []

for i,t in enumerate(titulos[:10], start=1):
    nombre.append(t.text)
    enlaces.append(t["href"])

df = pd.DataFrame({
    "Titular": nombre,
    "Enlaces": enlaces
})

print("TITULARES DE HACKER NEWS")
print(df.to_string(index=False))
df.to_excel("Ejemplo pandas.xlsx", index=False)