# crawlers/crawler_avancado.py
from katana import Crawler
import pandas as pd
import json
import time
from datetime import datetime
import os

class CrawlerWindows:
    def __init__(self):
        self.resultados = []
        self.pasta_resultados = "exports"
        
        # Criar pasta se não existir
        if not os.path.exists(self.pasta_resultados):
            os.makedirs(self.pasta_resultados)
    
    def processar_url(self, url, response):
        """Processa cada URL"""
        dados = {
            'url': url,
            'status': response.status_code,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'tamanho': len(response.html) if response.html else 0
        }
        
        self.resultados.append(dados)
        
        # Mostrar progresso
        print(f"[{len(self.resultados)}] {url} - Status: {response.status_code}")
    
    def salvar_resultados(self):
        """Salva resultados em múltiplos formatos"""
        if not self.resultados:
            print("Nenhum dado para salvar!")
            return
        
        df = pd.DataFrame(self.resultados)
        
        # Salvar em Excel
        excel_path = os.path.join(self.pasta_resultados, 'resultados.xlsx')
        df.to_excel(excel_path, index=False)
        print(f"Excel salvo: {excel_path}")
        
        # Salvar em JSON
        json_path = os.path.join(self.pasta_resultados, 'resultados.json')
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(self.resultados, f, indent=2, ensure_ascii=False)
        print(f"JSON salvo: {json_path}")
        
        # Salvar em CSV
        csv_path = os.path.join(self.pasta_resultados, 'resultados.csv')
        df.to_csv(csv_path, index=False, encoding='utf-8-sig')
        print(f"CSV salvo: {csv_path}")

def main():
    print("=" * 50)
    print("KATANA CRAWLER - WINDOWS")
    print("=" * 50)
    print()
    
    crawler = CrawlerWindows()
    
    # Configurar katana
    katana = Crawler(
        url="https://httpbin.org",
        max_threads=5,
        max_depth=2,
        on_result=crawler.processar_url
    )
    
    print("Iniciando crawling...")
    inicio = time.time()
    
    try:
        katana.start()
    except KeyboardInterrupt:
        print("\nCrawling interrompido pelo usuário")
    except Exception as e:
        print(f"\nErro: {e}")
    
    fim = time.time()
    
    print(f"\nTempo total: {fim - inicio:.2f} segundos")
    print(f"Total de URLs processadas: {len(crawler.resultados)}")
    
    # Salvar resultados
    crawler.salvar_resultados()
    
    print("\nCrawling finalizado!")

if __name__ == "__main__":
    main()
