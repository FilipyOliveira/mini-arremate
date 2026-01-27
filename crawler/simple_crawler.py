# -*- coding: utf-8 -*-
"""
CRAWLER HÍBRIDO MINI-ARREMATE
Estratégia: Código 1 (crawler tradicional) → Fallback → Código 2 (view-source + Selenium)
"""

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import time
import json
from datetime import datetime
import concurrent.futures
import re
import os
import random
from urllib import robotparser

# ============================================
# PARTE 1: CÓDIGO ORIGINAL DO CRAWLER
# ============================================

class MiniArremateCrawler:
    """Crawler tradicional (Código 1) - Primeira tentativa"""
    
    def __init__(self, api_url="http://backend:3000/auctions"):
        self.api_url = api_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'pt-BR,pt;q=0.9,en;q=0.8',
        })
        self.visited_urls = set()
        self.results = []
        self.failed_urls = []  # URLs que falharam para tentar com código 2
        
    def send_to_backend(self, data):
        """Envia dados para o backend"""
        try:
            response = requests.post(self.api_url, json=data, timeout=5)
            if response.status_code == 201:
                print(f"✅ [Código1] Enviado: {data['title'][:40]}...")
                return True
            else:
                print(f"❌ [Código1] Erro {response.status_code}")
                return False
        except Exception as e:
            print(f"⚠ [Código1] Backend offline")
            return False
    
    def extract_auction_data(self, html, url):
        """Extrai dados de leilão do HTML (método tradicional)"""
        soup = BeautifulSoup(html, 'html.parser')
        
        # Extrair título
        title = soup.find('address') or soup.find('title') or soup.find('h1')
        title_text = title.get_text(strip=True) if title else "Leilão sem título"
        
        # Padrões de regex para preços
        price_patterns = [
            r'R\$\s*([\d.,]+)',
            r'valor[\s:]*R\$\s*([\d.,]+)',
            r'lance[\s:]*R\$\s*([\d.,]+)',
            r'preço[\s:]*R\$\s*([\d.,]+)'
        ]
        
        price = 100000
        for pattern in price_patterns:
            matches = re.findall(pattern, html, re.IGNORECASE)
            if matches:
                try:
                    price_str = matches[0].replace('.', '').replace(',', '.')
                    price = float(price_str)
                    break
                except:
                    pass
        
        # Extrair descrição
        description = ""
        meta_desc = soup.find('meta', {'name': 'description'})
        if meta_desc:
            description = meta_desc.get('content', '')[:200]
        
        return {
            "title": title_text[:100],
            "initial_value": price,
            "link": url,
            "image_url": self.extract_first_image(soup, url),
            "status": "Aberto",
            "description": description,
            "source": "mini_arremate_crawler_v1",
            "method": "codigo1_tradicional",
            "crawled_at": datetime.now().isoformat()
        }
    
    def extract_first_image(self, soup, base_url):
        """Extrai primeira imagem"""
        img = soup.find('img')
        if img and img.get('src'):
            src = img['src']
            if not src.startswith(('http://', 'https://')):
                src = urljoin(base_url, src)
            return src
        return "https://via.placeholder.com/300"
    
    def fetch_page(self, url):
        """Tenta obter a página com método tradicional"""
        try:
            print(f"   🔄 [Código1] Tentando fetch tradicional: {url[:50]}...")
            response = self.session.get(url, timeout=15)
            
            if response.status_code == 200:
                return {
                    'success': True,
                    'html': response.text,
                    'status_code': response.status_code,
                    'method': 'requests_tradicional'
                }
            else:
                return {
                    'success': False,
                    'status_code': response.status_code,
                    'error': f"HTTP {response.status_code}"
                }
                
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'method': 'requests_tradicional'
            }
    
    def crawl_page(self, url, depth=0, max_depth=1):
        """Método principal do crawler tradicional"""
        if depth > max_depth or url in self.visited_urls:
            return None
        
        self.visited_urls.add(url)
        print(f"\n[Depth {depth}] 🕷️  Código1 processando: {url[:60]}...")
        
        result = self.fetch_page(url)
        
        if result['success']:
            # Sucesso! Extrair dados
            auction_data = self.extract_auction_data(result['html'], url)
            auction_data['fetch_method'] = result['method']
            self.results.append(auction_data)
            
            # Enviar para backend
            self.send_to_backend(auction_data)
            
            # Extrair links para continuar
            if depth < max_depth:
                soup = BeautifulSoup(result['html'], 'html.parser')
                links = self.extract_links(soup, url)
                
                with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
                    futures = []
                    for link in links[:5]:
                        futures.append(
                            executor.submit(self.crawl_page, link, depth + 1, max_depth)
                        )
                    
                    for future in concurrent.futures.as_completed(futures):
                        future.result()
            
            return auction_data
            
        else:
            # Falhou - registrar para tentar com código 2
            print(f"   ❌ [Código1] Falhou: {result.get('error', 'Erro desconhecido')}")
            self.failed_urls.append({
                'url': url,
                'error': result.get('error', 'Erro desconhecido'),
                'depth': depth
            })
            return None
    
    def extract_links(self, soup, base_url):
        """Extrai links válidos"""
        links = set()
        
        for tag in soup.find_all('a', href=True):
            href = tag['href']
            
            if href.startswith(('javascript:', 'mailto:', 'tel:', '#')):
                continue
            
            absolute_url = urljoin(base_url, href)
            parsed = urlparse(absolute_url)
            
            if parsed.scheme in ('http', 'https'):
                links.add(absolute_url)
        
        return list(links)
    
    def get_failed_urls(self):
        """Retorna URLs que falharam para tentar com código 2"""
        return [item['url'] for item in self.failed_urls]

# ============================================
# PARTE 2: CÓDIGO VIEW-SOURCE + SELENIUM
# ============================================

class ViewSourceSeleniumCrawler:
    """Crawler alternativo usando view-source e Selenium (Código 2)"""
    
    def __init__(self):
        self.results = []
        self.setup_dependencies()
    
    def setup_dependencies(self):
        """Configura dependências do Selenium"""
        self.selenium_available = False
        self.driver = None
        
        try:
            from selenium import webdriver
            from selenium.webdriver.chrome.service import Service
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
            from webdriver_manager.chrome import ChromeDriverManager
            import undetected_chromedriver as uc  # Para bypass de detecção
            
            self.selenium_modules = {
                'webdriver': webdriver,
                'Service': Service,
                'By': By,
                'EC': EC,
                'WebDriverWait': WebDriverWait
            }
            
            # Configurações para bypass
            self.USER_AGENTS = [
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 13_6) AppleWebKit/605.1.15",
            ]
            
            self.selenium_available = True
            print("✅ [Código2] Selenium disponível")
            
        except ImportError as e:
            print(f"⚠ [Código2] Selenium não disponível: {e}")
            self.selenium_available = False
    
    def init_driver(self):
        """Inicializa o driver do Chrome com configurações anti-detecção"""
        if not self.selenium_available or self.driver:
            return False
        
        try:
            import undetected_chromedriver as uc
            
            # Configurações avançadas para evitar detecção
            options = uc.ChromeOptions()
            
            # Argumentos para evitar detecção
            options.add_argument("--disable-blink-features=AutomationControlled")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--no-sandbox")
            options.add_argument(f"user-agent={random.choice(self.USER_AGENTS)}")
            options.add_argument("--window-size=1920,1080")
            
            # Remover propriedades de automação
            options.add_experimental_option("excludeSwitches", ["enable-automation"])
            options.add_experimental_option('useAutomationExtension', False)
            
            # Criar driver com undetected-chromedriver (melhor para bypass)
            self.driver = uc.Chrome(
                options=options,
                version_main=114  # Especificar versão se necessário
            )
            
            # Executar script para remover navegador webdriver
            self.driver.execute_script("""
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined
                });
            """)
            
            print("✅ [Código2] Driver Selenium inicializado")
            return True
            
        except Exception as e:
            print(f"❌ [Código2] Erro ao inicializar driver: {e}")
            self.driver = None
            return False
    
    def fetch_with_view_source(self, url):
        """
        Método principal: Acessa via view-source: para obter HTML bruto
        Usa Selenium renderizado se necessário
        """
        if not self.selenium_available:
            return {
                'success': False,
                'error': 'Selenium não disponível',
                'method': 'view_source'
            }
        
        try:
            # Inicializar driver se necessário
            if not self.driver:
                if not self.init_driver():
                    return {
                        'success': False,
                        'error': 'Não foi possível inicializar o driver',
                        'method': 'view_source'
                    }
            
            # Estratégia 1: Tentar view-source: direto
            view_source_url = f"view-source:{url}"
            print(f"   🔄 [Código2] Tentando view-source: {url[:50]}...")
            
            self.driver.get(view_source_url)
            time.sleep(3)  # Espera para carregar
            
            # Extrair HTML da página view-source
            html = self.driver.page_source
            
            # Se o view-source retornou conteúdo válido
            if html and len(html) > 100:
                print(f"   ✅ [Código2] View-source bem-sucedido")
                return {
                    'success': True,
                    'html': html,
                    'method': 'view_source_direct',
                    'url_used': view_source_url
                }
            
            # Estratégia 2: Se view-source falhou, tentar página normal com Selenium
            print(f"   🔄 [Código2] View-source falhou, tentando Selenium renderizado...")
            
            self.driver.get(url)
            time.sleep(5)  # Espera mais tempo para JS carregar
            
            # Rolagem para carregar conteúdo dinâmico
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight/2);")
            time.sleep(2)
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
            
            html = self.driver.page_source
            
            if html and len(html) > 100:
                print(f"   ✅ [Código2] Selenium renderizado bem-sucedido")
                return {
                    'success': True,
                    'html': html,
                    'method': 'selenium_rendered',
                    'url_used': url
                }
            else:
                return {
                    'success': False,
                    'error': 'HTML vazio ou muito curto',
                    'method': 'selenium_fallback'
                }
                
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'method': 'view_source_selenium'
            }
    
    def extract_auction_data_advanced(self, html, url):
        """
        Extrai dados com métodos mais agressivos (para quando o código 1 falha)
        """
        soup = BeautifulSoup(html, 'html.parser')
        
        # Estratégias múltiplas para título
        title = None
        title_selectors = [
            'address', 'title', 'h1', 'h2.product-title', 
            '.item-title', '[class*="title"]', '[class*="nome"]',
            'meta[property="og:title"]', 'meta[name="twitter:title"]'
        ]
        
        for selector in title_selectors:
            if selector.startswith('meta'):
                element = soup.find('meta', {'property': selector.split('[')[1].split('=')[1].strip("'\"")})
                if element:
                    title = element.get('content', '')
                    break
            else:
                element = soup.select_one(selector)
                if element:
                    title = element.get_text(strip=True)
                    if title and len(title) > 3:
                        break
        
        title_text = title if title else "Leilão sem título (Código2)"
        
        # Estratégias avançadas para preço
        price = 100000
        
        # 1. Busca por padrões no HTML inteiro
        price_patterns = [
            r'R\$\s*([\d.,]+)',  # R$ 150.000,00
            r'US\$\s*([\d.,]+)',  # US$ 1,500.00
            r'valor[\s:]*[\$\s]*([\d.,]+)',  # valor: 150.000,00
            r'lance[\s:]*[\$\s]*([\d.,]+)',  # lance: 150.000,00
            r'preço[\s:]*[\$\s]*([\d.,]+)',  # preço: 150.000,00
            r'[\$\s]*([\d.,]+)\s*reais',  # 150.000,00 reais
            r'vlr[\s:]*[\$\s]*([\d.,]+)',  # vlr: 150.000,00
            r'custo[\s:]*[\$\s]*([\d.,]+)',  # custo: 150.000,00
        ]
        
        all_prices = []
        for pattern in price_patterns:
            matches = re.findall(pattern, html, re.IGNORECASE)
            for match in matches:
                try:
                    price_str = match.replace('.', '').replace(',', '.')
                    price_val = float(price_str)
                    if 1000 <= price_val <= 10000000:  # Filtro razoável
                        all_prices.append(price_val)
                except:
                    pass
        
        if all_prices:
            price = max(all_prices)  # Pega o maior valor encontrado
        
        # 2. Busca em elementos específicos (fallback)
        if price == 100000:
            price_selectors = [
                '.price', '.valor', '.preco', '[class*="price"]',
                '[class*="valor"]', '[class*="preco"]', '.money',
                'span.price', 'div.valor', 'strong.preco'
            ]
            
            for selector in price_selectors:
                elements = soup.select(selector)
                for element in elements:
                    text = element.get_text(strip=True)
                    for pattern in price_patterns:
                        matches = re.findall(pattern, text, re.IGNORECASE)
                        if matches:
                            try:
                                price_str = matches[0].replace('.', '').replace(',', '.')
                                price = float(price_str)
                                break
                            except:
                                pass
                if price != 100000:
                    break
        
        # Descrição - estratégias múltiplas
        description = ""
        
        # Meta description
        meta_desc = soup.find('meta', {'name': 'description'})
        if meta_desc:
            description = meta_desc.get('content', '')[:200]
        
        # Fallback: primeiro parágrafo
        if not description or len(description) < 10:
            first_p = soup.find('p')
            if first_p:
                description = first_p.get_text(strip=True)[:200]
        
        # Fallback 2: qualquer conteúdo textual
        if not description or len(description) < 10:
            all_text = soup.get_text()
            # Pega um trecho razoável do texto
            if len(all_text) > 200:
                description = all_text[100:300].strip()
        
        # Imagem - estratégias múltiplas
        image_url = self.extract_image_advanced(soup, url)
        
        return {
            "title": title_text[:120],
            "initial_value": price,
            "link": url,
            "image_url": image_url,
            "status": "Aberto",
            "description": description,
            "source": "mini_arremate_crawler_v2",
            "method": "codigo2_viewsource",
            "crawled_at": datetime.now().isoformat(),
            "notes": "Extraído via método alternativo (view-source/Selenium)"
        }
    
    def extract_image_advanced(self, soup, base_url):
        """Extrai imagem com múltiplas estratégias"""
        # Prioridade 1: OG Image
        og_image = soup.find('meta', property='og:image')
        if og_image and og_image.get('content'):
            src = og_image['content']
            if not src.startswith(('http://', 'https://')):
                src = urljoin(base_url, src)
            return src
        
        # Prioridade 2: Imagens grandes (não ícones)
        images = soup.find_all('img', src=True)
        for img in images:
            src = img['src']
            # Ignorar imagens pequenas/ícones
            if any(keyword in src.lower() for keyword in ['icon', 'logo', 'spacer', 'pixel', 'blank', 'loading']):
                continue
            
            # Preferir imagens com atributos de tamanho
            if img.get('width') and int(img.get('width', 0)) > 100:
                if not src.startswith(('http://', 'https://')):
                    src = urljoin(base_url, src)
                return src
        
        # Prioridade 3: Primeira imagem qualquer
        if images:
            src = images[0]['src']
            if not src.startswith(('http://', 'https://')):
                src = urljoin(base_url, src)
            return src
        
        return "https://via.placeholder.com/300"
    
    def process_failed_url(self, url):
        """Processa uma URL que falhou no código 1"""
        print(f"\n🔄 [Código2] Tentando URL que falhou: {url[:60]}...")
        
        result = self.fetch_with_view_source(url)
        
        if result['success']:
            # Extrair dados com método avançado
            auction_data = self.extract_auction_data_advanced(result['html'], url)
            auction_data['fetch_method'] = result['method']
            auction_data['url_used'] = result.get('url_used', url)
            
            self.results.append(auction_data)
            print(f"   ✅ [Código2] Sucesso! Dados extraídos via {result['method']}")
            
            return auction_data
        else:
            print(f"   ❌ [Código2] Falhou também: {result.get('error', 'Erro desconhecido')}")
            return None
    
    def cleanup(self):
        """Limpeza do driver Selenium"""
        if self.driver:
            try:
                self.driver.quit()
                print("✅ [Código2] Driver Selenium finalizado")
            except:
                pass
            self.driver = None

# ============================================
# PARTE 3: CRAWLER HÍBRIDO COORDENADOR
# ============================================

class HybridCrawlerCoordinator:
    """Coordena os dois crawlers com fallback automático"""
    
    def __init__(self, api_url="http://backend:3000/auctions"):
        self.api_url = api_url
        self.crawler1 = MiniArremateCrawler(api_url)
        self.crawler2 = ViewSourceSeleniumCrawler()
        self.all_results = []
        self.stats = {
            'total_urls': 0,
            'success_crawler1': 0,
            'success_crawler2': 0,
            'failed_both': 0,
            'time_start': None,
            'time_end': None
        }
    
    def send_to_backend(self, data):
        """Envia dados para backend (comum para ambos)"""
        try:
            response = requests.post(self.api_url, json=data, timeout=5)
            if response.status_code == 201:
                print(f"✅ [Híbrido] Enviado ao backend: {data['title'][:40]}...")
                return True
            else:
                print(f"❌ [Híbrido] Erro no backend: {response.status_code}")
                return False
        except Exception as e:
            print(f"⚠ [Híbrido] Backend offline: {e}")
            return False
    
    def process_url(self, url, depth=0, max_depth=1):
        """Processa uma URL com estratégia de fallback"""
        if depth > max_depth:
            return
        
        print(f"\n{'='*60}")
        print(f"🔗 PROCESSANDO URL (Depth {depth}):")
        print(f"   {url}")
        print(f"{'='*60}")
        
        # PASSO 1: Tentar com Código 1 (crawler tradicional)
        print("\n🎯 PASSO 1: Tentando com Código 1 (crawler tradicional)...")
        result_crawler1 = self.crawler1.crawl_page(url, depth, max_depth)
        
        if result_crawler1:
            # Sucesso no código 1
            self.all_results.append(result_crawler1)
            self.stats['success_crawler1'] += 1
            print(f"✅ Sucesso com Código 1!")
            return result_crawler1
        
        # PASSO 2: Se falhou, tentar com Código 2 (view-source + Selenium)
        print("\n🔄 PASSO 2: Fallback para Código 2 (view-source + Selenium)...")
        result_crawler2 = self.crawler2.process_failed_url(url)
        
        if result_crawler2:
            # Sucesso no código 2
            self.all_results.append(result_crawler2)
            self.stats['success_crawler2'] += 1
            
            # Enviar para backend
            self.send_to_backend(result_crawler2)
            print(f"✅ Sucesso com Código 2 após fallback!")
            return result_crawler2
        else:
            # Falhou em ambos
            self.stats['failed_both'] += 1
            print(f"❌ Falhou em ambos os métodos para: {url[:50]}...")
            return None
    
    def run(self, start_urls, max_depth=1):
        """Executa o crawler híbrido"""
        print("="*70)
        print("🚀 CRAWLER HÍBRIDO MINI-ARREMATE")
        print("="*70)
        print("ESTRATÉGIA: Código 1 → Fallback → Código 2")
        print(f"URLs iniciais: {len(start_urls)}")
        print(f"Profundidade: {max_depth}")
        print("="*70)
        
        self.stats['time_start'] = datetime.now()
        self.stats['total_urls'] = len(start_urls)
        
        for url in start_urls:
            # Limpar "view-source:" se já estiver na URL
            if url.startswith("view-source:"):
                clean_url = url[12:]
                print(f"⚠ URL contém 'view-source:', limpando para: {clean_url[:50]}...")
                self.process_url(clean_url, max_depth=max_depth)
            else:
                self.process_url(url, max_depth=max_depth)
            
            # Pequena pausa entre URLs
            time.sleep(1)
        
        # Processar URLs que falharam durante o crawling recursivo
        failed_from_crawler1 = self.crawler1.get_failed_urls()
        if failed_from_crawler1:
            print(f"\n🔄 Processando {len(failed_from_crawler1)} URLs que falharam no Código 1...")
            for failed_url in failed_from_crawler1:
                self.process_url(failed_url, max_depth=0)  # max_depth=0 para não seguir links
        
        self.stats['time_end'] = datetime.now()
        
        # Limpeza
        self.crawler2.cleanup()
        
        # Estatísticas
        self.print_statistics()
        
        # Salvar resultados
        if self.all_results:
            self.save_results()
        
        return self.all_results
    
    def print_statistics(self):
        """Exibe estatísticas da execução"""
        print("\n" + "="*70)
        print("📊 ESTATÍSTICAS DA EXECUÇÃO")
        print("="*70)
        
        if self.stats['time_start'] and self.stats['time_end']:
            duration = (self.stats['time_end'] - self.stats['time_start']).total_seconds()
            print(f"⏰ Duração total: {duration:.1f} segundos")
        
        print(f"🔗 URLs processadas: {self.stats['total_urls']}")
        print(f"✅ Sucessos Código 1: {self.stats['success_crawler1']}")
        print(f"✅ Sucessos Código 2: {self.stats['success_crawler2']}")
        print(f"❌ Falhas em ambos: {self.stats['failed_both']}")
        
        success_rate = ((self.stats['success_crawler1'] + self.stats['success_crawler2']) / 
                       max(1, self.stats['total_urls'])) * 100
        print(f"📈 Taxa de sucesso total: {success_rate:.1f}%")
        
        if self.stats['success_crawler2'] > 0:
            improvement = (self.stats['success_crawler2'] / 
                         max(1, self.stats['success_crawler1'] + self.stats['success_crawler2'])) * 100
            print(f"📈 Código 2 melhorou em: {improvement:.1f}% dos casos")
        
        print("="*70)
    
    def save_results(self, filename='crawler_results_hybrid.json'):
        """Salva resultados em JSON"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.all_results, f, indent=2, ensure_ascii=False)
        print(f"💾 Resultados salvos em: {filename}")
        
        # CSV opcional
        try:
            import pandas as pd
            df = pd.DataFrame(self.all_results)
            csv_file = filename.replace('.json', '.csv')
            df.to_csv(csv_file, index=False, encoding='utf-8-sig')
            print(f"📊 Resultados CSV: {csv_file}")
        except:
            print("⚠ Pandas não disponível, pulando CSV")

# ============================================
# INTERFACE DE USO E EXEMPLOS
# ============================================

def test_individual_url(url):
    """Testa uma URL individualmente com ambos os métodos"""
    print("🧪 TESTE INDIVIDUAL DE URL")
    print("="*50)
    
    coordinator = HybridCrawlerCoordinator()
    
    # Testar Código 1
    print("\n1️⃣ TESTANDO CÓDIGO 1 (Tradicional)...")
    result1 = coordinator.crawler1.fetch_page(url)
    
    if result1['success']:
        data1 = coordinator.crawler1.extract_auction_data(result1['html'], url)
        print(f"   ✅ Sucesso! Título: {data1['title'][:50]}...")
        print(f"   💰 Valor encontrado: R$ {data1['initial_value']:,.2f}")
    else:
        print(f"   ❌ Falhou: {result1.get('error', 'Erro desconhecido')}")
    
    # Testar Código 2
    print("\n2️⃣ TESTANDO CÓDIGO 2 (View-source + Selenium)...")
    
    # Inicializar Selenium
    if coordinator.crawler2.selenium_available:
        coordinator.crawler2.init_driver()
        result2 = coordinator.crawler2.fetch_with_view_source(url)
        
        if result2['success']:
            data2 = coordinator.crawler2.extract_auction_data_advanced(result2['html'], url)
            print(f"   ✅ Sucesso via {result2['method']}!")
            print(f"   📝 Título: {data2['title'][:50]}...")
            print(f"   💰 Valor encontrado: R$ {data2['initial_value']:,.2f}")
            print(f"   🛠 Método usado: {result2['method']}")
        else:
            print(f"   ❌ Falhou: {result2.get('error', 'Erro desconhecido')}")
        
        coordinator.crawler2.cleanup()
    else:
        print("   ⚠ Selenium não disponível para teste")
    
    print("\n" + "="*50)

def main():
    """Função principal com menu"""
    print("\n" + "="*70)
    print("🤖 CRAWLER HÍBRIDO MINI-ARREMATE")
    print("="*70)
    
    while True:
        print("\n📋 MENU PRINCIPAL:")
        print("1. Executar crawler híbrido completo")
        print("2. Testar URL individualmente")
        print("3. Usar apenas Código 1 (tradicional)")
        print("4. Usar apenas Código 2 (view-source + Selenium)")
        print("5. Ver resultados anteriores")
        print("6. Sair")
        
        choice = input("\nEscolha (1-6): ").strip()
        
        if choice == "1":
            print("\n🌐 EXECUTANDO CRAWLER HÍBRIDO")
            print("-"*50)
            
            urls_input = input("Digite URLs (separadas por vírgula) ou Enter para exemplo: ").strip()
            
            if urls_input:
                urls = [url.strip() for url in urls_input.split(',') if url.strip()]
            else:
                # URLs de exemplo
                urls = [
                    "https://www.leilaoimovel.com.br/imovel/mg/belo-horizonte/residencial-serra-4-quartos-area-de-servico-3-wc-wc-emp-2-salas-2-lavabos-cozinha-imovel-caixa-economica-federal-cef-2151061-1444402845695-venda-direta-caixa",
                    "https://www.zukkin.com.br/imovel/apartamento-belo-horizonte-moema-rua-jose-americo-213374852",
                ]
                print(f"Usando URLs de exemplo: {len(urls)} URLs")
            
            depth = input("Profundidade (0-2, padrão=1): ").strip()
            try:
                depth = int(depth) if depth else 1
                depth = max(0, min(2, depth))
            except:
                depth = 1
            
            crawler = HybridCrawlerCoordinator()
            results = crawler.run(urls, max_depth=depth)
            
            print(f"\n🎉 Processamento completo! {len(results)} resultados obtidos.")
            
        elif choice == "2":
            url = input("\n🔗 URL para testar: ").strip()
            if url:
                test_individual_url(url)
            else:
                print("❌ URL inválida!")
        
        elif choice == "3":
            print("\n🔄 Executando apenas Código 1 (tradicional)...")
            url = input("URL: ").strip()
            if url:
                crawler1 = MiniArremateCrawler()
                result = crawler1.crawl_page(url, max_depth=0)
                if result:
                    print(f"✅ Sucesso! Título: {result['title']}")
                else:
                    print("❌ Falhou!")
        
        elif choice == "4":
            print("\n🔄 Executando apenas Código 2 (view-source + Selenium)...")
            url = input("URL: ").strip()
            if url:
                crawler2 = ViewSourceSeleniumCrawler()
                if crawler2.selenium_available:
                    crawler2.init_driver()
                    result = crawler2.process_failed_url(url)
                    if result:
                        print(f"✅ Sucesso! Título: {result['title']}")
                    else:
                        print("❌ Falhou!")
                    crawler2.cleanup()
                else:
                    print("❌ Selenium não disponível!")
        
        elif choice == "5":
            try:
                with open('crawler_results_hybrid.json', 'r', encoding='utf-8') as f:
                    results = json.load(f)
                    print(f"\n📊 Resultados anteriores ({len(results)} itens):")
                    for i, item in enumerate(results[:10], 1):
                        method = item.get('method', 'N/A')
                        print(f"{i:2d}. [{method}] {item['title'][:50]}... - R$ {item['initial_value']:,.2f}")
            except:
                print("\n⚠ Nenhum resultado anterior encontrado")
        
        elif choice == "6":
            print("\n👋 Saindo...")
            break
        
        else:
            print("❌ Opção inválida!")

if __name__ == "__main__":
    # Verificar dependências
    print("🔍 Verificando dependências...")
    
    try:
        import requests
        from bs4 import BeautifulSoup
        print("✅ requests e BeautifulSoup disponíveis")
    except ImportError:
        print("❌ requests ou BeautifulSoup não disponíveis")
        print("Execute: pip install requests beautifulsoup4")
        exit(1)
    
    try:
        from selenium import webdriver
        print("✅ Selenium disponível")
    except ImportError:
        print("⚠ Selenium não disponível - Código 2 limitado")
        print("Execute: pip install selenium webdriver-manager")
    
    try:
        import undetected_chromedriver as uc
        print("✅ undetected-chromedriver disponível (melhor para bypass)")
    except ImportError:
        print("⚠ undetected-chromedriver não disponível")
        print("Para melhor bypass: pip install undetected-chromedriver")
    
    main()