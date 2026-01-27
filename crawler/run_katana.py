# crawler/run_katana.py - NOVO ARQUIVO
import sys
import os
from pathlib import Path
import requests
import time
import re
from datetime import datetime

# Configurações
API_URL = "http://backend:3000/auctions"

def send_auction(data):
    """Envia dados para o backend (mesma função do main.py)"""
    try:
        response = requests.post(API_URL, json=data)
        if response.status_code == 201:
            print(f"✔ Enviado: {data['title'][:50]}...")
            return True
        else:
            print(f"❌ Erro {response.status_code}: {data['title'][:30]}...")
            return False
    except requests.exceptions.ConnectionError:
        print(f"⚠ Backend offline para: {data['title'][:30]}...")
        return False

def test_backend_connection():
    """Testa conexão com backend"""
    try:
        test_url = API_URL.replace("/auctions", "/health")
        response = requests.get(test_url, timeout=5)
        return response.status_code == 200
    except:
        return False

def run_katana_crawler():
    """Executa o Katana crawler"""
    print("="*60)
    print("🕷️ KATANA CRAWLER - Execução Controlada")
    print("="*60)
    
    try:
        # Tentar importar Katana
        from katana import Crawler
        print("✅ Katana importado com sucesso!")
        
    except ImportError:
        print("❌ Katana não está instalado!")
        print("\nPara instalar:")
        print("1. Ative o ambiente virtual:")
        print("   venv_katana\\Scripts\\activate.bat")
        print("2. Instale o Katana:")
        print("   pip install katana-scanner")
        print("3. Execute novamente: python run_katana.py")
        return False
    
    # Testar backend
    print("\n🔗 Testando conexão com backend...")
    if not test_backend_connection():
        print("⚠ Backend parece estar offline")
        print("Deseja continuar apenas com teste do crawler?")
        resp = input("(s/N): ").strip().lower()
        if resp not in ['s', 'sim', 'y', 'yes']:
            return False
    
    # Configurar crawler de TESTE (site seguro)
    print("\n🔧 Configurando crawler de teste...")
    print("Site alvo: httpbin.org (site de teste para HTTP)")
    
    def process_url(url, response):
        """Processa cada URL encontrada"""
        timestamp = datetime.now().strftime('%H:%M:%S')
        
        if response.status_code == 200:
            # Extrair título da página
            title = "Sem título"
            if response.html:
                title_match = re.search(r'<title>(.*?)</title>', response.html, re.IGNORECASE)
                if title_match:
                    title = title_match.group(1).strip()[:50]
            
            print(f"[{timestamp}] ✅ {url[:50]}...")
            print(f"   Título: {title}")
            print(f"   Tamanho: {len(response.html) if response.html else 0} caracteres")
            
            # Criar dados de exemplo
            auction_data = {
                "title": f"Teste Katana: {title}",
                "initial_value": 150000 + hash(url) % 100000,  # Valor aleatório
                "link": url,
                "image_url": "https://via.placeholder.com/300",
                "status": "Aberto",
                "source": "katana_test",
                "crawled_at": datetime.now().isoformat()
            }
            
            # Tentar enviar para backend
            send_auction(auction_data)
            
        else:
            print(f"[{timestamp}] ❌ {url[:50]}... - Status: {response.status_code}")
    
    # Criar crawler com configurações SEGURAS
    try:
        crawler = Crawler(
            url="https://httpbin.org",  # Site de teste seguro
            max_threads=2,              # Poucas threads para teste
            max_depth=1,                # Apenas primeira página
            timeout=15,                 # Timeout curto
            on_result=process_url
        )
        
        print("\n▶ Iniciando crawler de teste...")
        print("   Threads: 2")
        print("   Profundidade: 1")
        print("   Timeout: 15s")
        print("-" * 40)
        
        crawler.start()
        
        print("-" * 40)
        print("✅ Crawler de teste concluído!")
        return True
        
    except Exception as e:
        print(f"\n❌ Erro ao executar crawler: {e}")
        return False

def main():
    """Função principal com menu"""
    print("\n" + "="*60)
    print("MINI-ARREMATE - Teste do Katana Crawler")
    print("="*60)
    
    print("\nEste arquivo executa APENAS o Katana crawler.")
    print("Seu código original (main.py) permanece intacto.\n")
    
    print("Opções:")
    print("1. Executar teste do Katana (site seguro)")
    print("2. Verificar instalação")
    print("3. Criar exemplo de crawler personalizado")
    print("4. Voltar para main.py original")
    print("5. Sair")
    
    while True:
        try:
            choice = input("\nEscolha (1-5): ").strip()
            
            if choice == "1":
                print("\n" + "="*40)
                print("EXECUTANDO TESTE DO KATANA")
                print("="*40)
                run_katana_crawler()
                
            elif choice == "2":
                check_installation()
                
            elif choice == "3":
                create_example_crawler()
                
            elif choice == "4":
                print("\nPara executar seu código original:")
                print("  python main.py")
                print("\nSeu main.py envia dados estáticos para o backend.")
                return
                
            elif choice == "5":
                print("\n👋 Saindo...")
                return
                
            else:
                print("❌ Opção inválida")
                
        except KeyboardInterrupt:
            print("\n\n⚠ Operação cancelada")
            return

def check_installation():
    """Verifica se tudo está instalado"""
    print("\n🔍 Verificando instalação...")
    
    checks = []
    
    # 1. Python
    try:
        import sys
        version = sys.version
        checks.append(("✅", f"Python {version.split()[0]}"))
    except:
        checks.append(("❌", "Python não encontrado"))
    
    # 2. Katana
    try:
        from katana import Crawler
        checks.append(("✅", "Katana Scanner"))
    except ImportError:
        checks.append(("❌", "Katana Scanner (pip install katana-scanner)"))
    
    # 3. Requests
    try:
        import requests
        checks.append(("✅", f"Requests {requests.__version__}"))
    except ImportError:
        checks.append(("❌", "Requests (pip install requests)"))
    
    # 4. Ambiente virtual
    venv_path = Path("venv_katana")
    if venv_path.exists():
        checks.append(("✅", "Ambiente virtual (venv_katana/)"))
    else:
        checks.append(("⚠", "Ambiente virtual não encontrado"))
    
    # 5. Pastas
    folders = ["crawlers", "data", "exports", "logs"]
    for folder in folders:
        if Path(folder).exists():
            checks.append(("✅", f"Pasta '{folder}'"))
        else:
            checks.append(("⚠", f"Pasta '{folder}' faltando"))
    
    # Mostrar resultados
    print("\n" + "-"*40)
    for status, msg in checks:
        print(f"{status} {msg}")
    print("-"*40)

def create_example_crawler():
    """Cria um exemplo de crawler personalizado"""
    print("\n📝 Criando exemplo de crawler personalizado...")
    
    example_code = '''# crawlers/meu_crawler.py
from katana import Crawler
import requests
import re
from datetime import datetime

# Configuração (ajuste conforme necessário)
API_URL = "http://backend:3000/auctions"

def send_to_backend(data):
    """Envia dados para o backend"""
    try:
        response = requests.post(API_URL, json=data)
        return response.status_code == 201
    except:
        return False

def extract_auction_info(html, url):
    """Extrai informações de leilão do HTML"""
    # EXEMPLO: Ajuste esta função para seu site específico
    
    # Extrair título
    title_match = re.search(r'<title>(.*?)</title>', html, re.IGNORECASE)
    title = title_match.group(1).strip() if title_match else "Sem título"
    
    # Extrair preço (exemplo)
    price_match = re.search(r'R\\$\\s*([\\d.,]+)', html)
    price = float(price_match.group(1).replace('.', '').replace(',', '.')) if price_match else 100000
    
    return {
        "title": title[:100],
        "initial_value": price,
        "link": url,
        "image_url": "https://via.placeholder.com/300",
        "status": "Aberto",
        "source": "meu_crawler"
    }

def process_page(url, response):
    """Processa cada página encontrada"""
    if response.status_code == 200 and response.html:
        print(f"Processando: {url}")
        
        # Extrair dados
        auction_data = extract_auction_info(response.html, url)
        
        # Enviar para backend
        if send_to_backend(auction_data):
            print(f"✅ Enviado: {auction_data['title']}")
        else:
            print(f"❌ Falha: {auction_data['title']}")

def main():
    """Função principal do crawler"""
    print("Meu Crawler Personalizado")
    print("=" * 40)
    
    # URL inicial (substitua pela sua)
    start_url = "https://exemplo-leiloes.com.br"
    
    # Configurar crawler
    crawler = Crawler(
        url=start_url,
        max_threads=5,
        max_depth=2,
        on_result=process_page
    )
    
    # Executar
    print(f"Iniciando em: {start_url}")
    crawler.start()
    print("Crawling concluído!")

if __name__ == "__main__":
    main()
'''
    
    # Criar pasta se não existir
    crawlers_dir = Path("crawlers")
    crawlers_dir.mkdir(exist_ok=True)
    
    # Salvar arquivo
    file_path = crawlers_dir / "meu_crawler.py"
    file_path.write_text(example_code, encoding='utf-8')
    
    print(f"✅ Exemplo criado: {file_path}")
    print("\nPara executar:")
    print(f"  python {file_path}")

if __name__ == "__main__":
    main()