import requests

prato = input('qual o seu prato: ')
bebida = input('qual a sua bebida: ')
mesa = int(input('qual o número da sua mesa: '))


pedido={
    'Prato': prato,
    'Bebida': bebida,
    'Mesa': mesa
}

dados = requests.post('https://68dd8c16d7b591b4b78cc263.mockapi.io/Restaurante' , pedido )

dadosTratados = dados.json()


