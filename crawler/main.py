# crawler/main.py - SEU CÓDIGO ORIGINAL (NÃO ALTERE!)
import requests
import time

API_URL = "http://backend:3000/auctions"

auctions_data = [
    {
        "title": "Apartamento em SP - Zona Sul",
        "initial_value": 320000,
        "link": "https://exemplo.com/leilao/apto-sp-zs",
        "image_url": "https://via.placeholder.com/300",
        "status": "Aberto"
    },
    {
        "title": "Casa em MG - Belo Horizonte",
        "initial_value": 450000,
        "link": "https://exemplo.com/leilao/casa-mg",
        "image_url": "https://via.placeholder.com/300",
        "status": "Aberto"
    },
    {
        "title": "Terreno no Interior de SP",
        "initial_value": 180000,
        "link": "https://exemplo.com/leilao/terreno-sp",
        "image_url": "https://via.placeholder.com/300",
        "status": "Encerrado"
    }
]

def send_auction(data):
    response = requests.post(API_URL, json=data)
    if response.status_code == 201:
        print(f"✔ Enviado: {data['title']}")
    else:
        print(f"❌ Erro ao enviar {data['title']}: {response.text}")

if __name__ == "__main__":
    print("🕷️ Crawler iniciado...")
    time.sleep(5)  # espera backend subir

    for auction in auctions_data:
        send_auction(auction)
        time.sleep(1)

    print("✅ Crawler finalizado.")