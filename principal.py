"""1 - Crie um programa que gere senhas aleatórias com letras, números e símbolos e que o usuário  também escolha o tamanho da senha  para criar senhas seguras automaticamente.
Dica: Utilize a biblioteca random e string do Python para facilitar a geração das senhas."""
import random
import string
def gerar_senha(tamanho):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    return senha
if __name__ == "__main__":
    try:
        tamanho = int(input("Digite o tamanho desejado para a senha: "))
        if tamanho <= 0:
            print("Por favor, insira um número positivo.")
        else:
            senha_gerada = gerar_senha(tamanho)
            print(f"Senha gerada: {senha_gerada}")
    except ValueError:
        print("Entrada inválida. Por favor, insira um número inteiro.")
        

#----------------------------------------------------------------------------------------------

""""2 - Crie um programa que  acesse a API Random User Generator para buscar um usuário fictício aleatório.
exibindo o nome, e-mail e país desse usuário, caso houver erro na conexão, mostre uma mensagem de falha."""

import requests

url = "https://randomuser.me/api/"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()  # verifica erros HTTP

    data = response.json()
    user = data["results"][0]

    nome = f'{user["name"]["first"]} {user["name"]["last"]}'
    email = user["email"]
    pais = user["location"]["country"]

    print("Usuário gerado com sucesso:")
    print(f"Nome : {nome}")
    print(f"E-mail: {email}")
    print(f"País  : {pais}")

except requests.exceptions.RequestException:
    print("❌ Falha ao conectar à API Random User Generator.")
except (KeyError, IndexError):
    print("❌ Erro ao processar os dados retornados pela API.")


#----------------------------------------------------------------------------------------------

""""3 - Crie um programa que consulte informações de um CEP na API ViaCEP, retorne logradouro, bairro, cidade e estado do CEP digitado,
caso o CEP não existir ou houver erro na requisição, mostre uma mensagem de falha."""

import requests
def consultar_cep(cep):
    url = f"https://viacep.com.br/ws/{cep}/json/"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()  # Verifica erros HTTP

        data = response.json()
        if "erro" in data:
            print("❌ CEP não encontrado.")
            return

        logradouro = data.get("logradouro", "N/A")
        bairro = data.get("bairro", "N/A")
        cidade = data.get("localidade", "N/A")
        estado = data.get("uf", "N/A")

        print("Informações do CEP:")
        print(f"Logradouro: {logradouro}")
        print(f"Bairro    : {bairro}")
        print(f"Cidade    : {cidade}")
        print(f"Estado    : {estado}")

    except requests.exceptions.RequestException:
        print("❌ Falha ao conectar à API ViaCEP.")
if __name__ == "__main__":
    cep_input = input("Digite o CEP (somente números): ")
    consultar_cep(cep_input)

#----------------------------------------------------------------------------------------------

"""4 - Crie um programa que realize consultas a cotações de moedas em relação ao Real (BRL) usando a API AwesomeAPI, mostre valor atual, máxima, mínima e data/hora da última atualização,
caso a moeda não existir ou houver erro na requisição, retorne uma mensagem de erro."""

import requests
def consultar_cotacao(moeda):
    url = f"https://economia.awesomeapi.com.br/json/last/{moeda}-BRL"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()  # Verifica erros HTTP

        data = response.json()
        key = f"{moeda}BRL"
        if key not in data:
            print("❌ Moeda não encontrada.")
            return

        cotacao = data[key]
        valor_atual = cotacao.get("bid", "N/A")
        valor_maximo = cotacao.get("high", "N/A")
        valor_minimo = cotacao.get("low", "N/A")
        ultima_atualizacao = cotacao.get("create_date", "N/A")

        print(f"Cotação da moeda {moeda} em relação ao BRL:")
        print(f"Valor Atual       : {valor_atual}")
        print(f"Valor Máximo      : {valor_maximo}")
        print(f"Valor Mínimo      : {valor_minimo}")
        print(f"Última Atualização: {ultima_atualizacao}")

    except requests.exceptions.RequestException:
        print("❌ Falha ao conectar à API AwesomeAPI.")
if __name__ == "__main__":
    moeda_input = input("Digite o código da moeda (ex: USD, EUR, GBP): ").upper()
    consultar_cotacao(moeda_input)

#----------------------------------------------------------------------------------------------






            