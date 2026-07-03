import json
import subprocess
import os
import requests

TOPIC = "meu-pc-comandos-x7f2"  # troque por um nome único e secreto
URL = f"https://ntfy.sh/{TOPIC}/json"

CAMINHO_PLANILHA = r"C:\Users\usuario\Desktop\planilha_y.xlsx"

ACOES = {
    "banana": lambda: subprocess.Popen(["python", "programa_x.py"]),
    "maca":   lambda: os.startfile(CAMINHO_PLANILHA),
}

def escutar():
    with requests.get(URL, stream=True, timeout=None) as resp:
        for linha in resp.iter_lines():
            if not linha:
                continue
            evento = json.loads(linha)
            if evento.get("event") != "message":
                continue

            texto = evento.get("message", "").strip().lower()
            print(f"Mensagem recebida: {texto!r}")

            acao = ACOES.get(texto)
            if acao:
                acao()
            else:
                print("Nenhuma ação definida para essa mensagem.")

if __name__ == "__main__":
    while True:
        try:
            escutar()
        except requests.exceptions.RequestException as e:
            print(f"Conexão caiu ({e}), reconectando...")
