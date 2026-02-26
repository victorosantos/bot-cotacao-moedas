import requests

def obter_cotacoes():
    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,BTC-BRL"
    response = requests.get(url)
    return response.json()

def menu():
    while True:
        print("\n=== BOT DE COTAÇÃO ===")
        print("1 - Ver Dólar")
        print("2 - Ver Euro")
        print("3 - Ver Bitcoin")
        print("4 - Ver Todas")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        dados = obter_cotacoes()

        if opcao == "1":
            print(f"Dólar: R$ {dados['USDBRL']['bid']}")
        elif opcao == "2":
            print(f"Euro: R$ {dados['EURBRL']['bid']}")
        elif opcao == "3":
            print(f"Bitcoin: R$ {dados['BTCBRL']['bid']}")
        elif opcao == "4":
            print(f"Dólar: R$ {dados['USDBRL']['bid']}")
            print(f"Euro: R$ {dados['EURBRL']['bid']}")
            print(f"Bitcoin: R$ {dados['BTCBRL']['bid']}")
        elif opcao == "0":
            print("Encerrando o bot...")
            break
        else:
            print("Opção inválida!")

menu()