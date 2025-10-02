import requests

dados = requests.get("https://api.chucknorris.io/jokes/random")

#print(dados.json()['value']) 

print(dados.json().get('icon_url')) # mais completo


requests.delete #deleta informação0