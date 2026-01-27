# crawlers/exemplo_basico.py
from katana import Crawler
import time
from datetime import datetime

def handler(url, response):
    """Processa cada URL encontrada"""
    timestamp = datetime.now().strftime('%H:%M:%S')
    print(f"[{timestamp}] {url} - Status: {response.status_code}")
    
    # Salvar conteúdo em data/ (se necessário)
    if response.status_code == 200 and response.html:
        filename = url.replace('https://', '').replace('http://', '').replace('/', '_')
        filename = filename[:50] + '.html'
        
        with open(f'data/{filename}', 'w', encoding='utf-8') as f:
            f.write(response.html[:5000])  # Limitar tamanho

if __name__ == "__main__":
    print("=" * 50)
    print("EXEMPLO BÁSICO - Katana Crawler")
    print("=" * 50)
    
    crawler = Crawler(
        url="https://httpbin.org",  # URL de teste
        max_threads=5,
        max_depth=1,
        on_result=handler
    )
    
    print("Iniciando crawler...")
    crawler.start()
    print("Crawling concluído!")
