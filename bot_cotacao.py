import requests

def obter_cotacoes():
    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,BTC-BRL"

    try:
        response = requests.get(url)
        dados = response.json()

        dolar = dados['USDBRL']['bid']
        euro = dados['EURBRL']['bid']
        bitcoin = dados['BTCBRL']['bid']

        print("COTAÇÃO ATUAL:")
        print(f"Dólar: R$ {dolar}")
        print(f"Euro: R$ {euro}")
        print(f"Bitcoin: R$ {bitcoin}")
    except Exception as erro:
        print("Erro ao buscar cotação:", erro)

obter_cotacoes()