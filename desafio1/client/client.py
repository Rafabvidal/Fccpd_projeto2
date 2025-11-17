import os
import time
import requests

SERVER_URL = os.getenv("SERVER_URL", "http://server:8080/ping")

def main():
    while True:
        try:
            print(f"Fazendo requisição para {SERVER_URL}...")
            resp = requests.get(SERVER_URL, timeout=5)
            print("Status:", resp.status_code)
            print("Resposta:", resp.json())
        except Exception as e:
            print("Erro ao chamar servidor:", e)
        print("-" * 40)
        time.sleep(5)

if __name__ == "__main__":
    main()
