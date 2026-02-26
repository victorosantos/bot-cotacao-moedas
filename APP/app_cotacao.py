import requests
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

url = "https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,BTC-BRL"

def obter_cotacoes():
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        messagebox.showerror("ERRO", "Não foi possível obter as cotações.")
        return None

def atualizar_cotacoes():
    dados = obter_cotacoes()
    if dados:
        dolar = float(dados['USDBRL']['bid'])
        euro = float(dados['EURBRL']['bid'])
        bitcoin = float(dados['BTCBRL']['bid'])

        label_dolar.config(text=f"Dólar (USD): R$ {dolar:.2f}")
        label_euro.config(text=f"Euro (EUR): R$ {euro:.2f}")
        label_bitcoin.config(text=f"Bitcoin (BTC): R$ {bitcoin:.2f}")

        horario = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        label_atualizacao.config(text=f"Atualizado em: {horario}")

janela = tk.Tk()
janela.title("Bot de cotação de moedas")
janela.geometry("400x300")
janela.resizable(False, False)
janela.configure(bg="#1e1e2f")

titulo = tk.Label(
    janela,
    text="Cotacao de Moedas",
    font=("Arial", 18, "bold"),
    bg="#1e1e2f",
    fg="white"
)
titulo.pack(pady=15)

botao_atualizar = tk.Button(
    janela,
    text="Atualizar Cotações",
    font=("Arial",12,"bold"),
    bg="#4CAF50",
    fg="white",
    padx=10,
    pady=5,
    command=atualizar_cotacoes
)
botao_atualizar.pack(pady=10)

label_dolar = tk.Label(janela, text="Dólar (USD): --", font=("Arial", 12), bg="#1e1e2f", fg="white")
label_dolar.pack(pady=5)

label_euro = tk.Label(janela, text="Euro (EUR): --", font=("Arial", 12), bg="#1e1e2f", fg="white")
label_euro.pack(pady=5)

label_bitcoin = tk.Label(janela, text="Bitcoin (BTC): --", font=("Arial", 12), bg="#1e1e2f", fg="white")
label_bitcoin.pack(pady=5)

label_atualizacao = tk.Label(janela, text="Atualizado em: --", font=("Arial", 10), bg="#1e1e2f", fg="lightgray")
label_atualizacao.pack(pady=15)

janela.mainloop()