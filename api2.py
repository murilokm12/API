#06502325

import requests

cep=input('Digite seu cep: ')

dados=requests.get(f'https://viacep.com.br/ws/{cep}/json/')

dadosTratados = dados.json()

print(dadosTratados.get('bairro'))

print(dadosTratados.get('logradouro'))

print(dadosTratados.get(f'cep'))

 