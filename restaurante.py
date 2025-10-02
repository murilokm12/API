import requests

dados=requests.get('https://68dd8c16d7b591b4b78cc263.mockapi.io/Restaurante')

print(dados.json())
print(dados.json().get('prato'))