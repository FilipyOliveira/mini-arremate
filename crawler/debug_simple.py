# debug_simple.py - Debug simplificado
import sys
import os

# Adiciona o diretório atual ao path
sys.path.insert(0, os.path.dirname(__file__))

print("🔧 DEBUG SIMPLIFICADO - CRAWLER")
print("="*50)

# Teste básico - não executa o crawler real ainda
def test_basic_functions():
    """Testa funções básicas sem fazer requests"""
    
    # HTML de exemplo para teste
    test_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Leilão Apartamento SP - R$ 350.000,00</title>
        <meta name="description" content="Excelente apartamento com 3 quartos">
    </head>
    <body>
        <h1>Apartamento na Zona Sul</h1>
        <p>Valor: <strong>R$ 350.000,00</strong></p>
        <p>Melhor lance: R$ 320.000,00</p>
        <img src="/imagens/apartamento.jpg" alt="Foto">
        <a href="/outros-leiloes">Ver mais leilões</a>
        <a href="https://www.google.com">Google</a>
    </body>
    </html>
    """
    
    print("\n1. Testando importações...")
    try:
        from simple_crawler import MiniArremateCrawler
        print("✅ MiniArremateCrawler importado")
        
        # Cria instância
        crawler = MiniArremateCrawler()
        print("✅ Crawler instanciado")
        
        print("\n2. Testando extração de dados...")
        
        # Mock da função send_to_backend para não tentar conectar
        def mock_send(data):
            print(f"📤 [MOCK] Enviaria para backend: {data['title']}")
            return True
        
        crawler.send_to_backend = mock_send
        
        print("\n3. Extraindo dados do HTML de teste...")
        result = crawler.extract_auction_data(test_html, "https://exemplo.com/leilao/1")
        
        print("\n✅ DADOS EXTRAÍDOS:")
        for key, value in result.items():
            print(f"   {key}: {value}")
        
        print("\n4. Testando extração de links...")
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(test_html, 'html.parser')
        links = crawler.extract_links(soup, "https://exemplo.com")
        
        print(f"✅ Links encontrados: {len(links)}")
        for link in links:
            print(f"   - {link}")
        
        print("\n5. Testando extração de imagem...")
        img_url = crawler.extract_first_image(soup, "https://exemplo.com")
        print(f"✅ URL da imagem: {img_url}")
        
        print("\n" + "="*50)
        print("🎯 DEBUG CONCLUÍDO COM SUCESSO!")
        print("\nPróximo passo: Executar crawler em site real")
        
        # Pergunta se quer continuar
        resposta = input("\nExecutar crawler em site real? (s/N): ").lower()
        if resposta in ['s', 'sim']:
            print("\nExecutando crawler em https://httpbin.org (site de teste)...")
            crawler.run(["https://www.leilaoimovel.com.br/imovel/mg/belo-horizonte/residencial-residencial-honduras-2-quartos-1-vaga-na-garagem-wc-sala-cozinha-imovel-caixa-economica-federal-cef-2636856-8787710971110-venda-direta-caixa"], max_depth=0)
        
    except Exception as e:
        print(f"\n❌ ERRO: {e}")
        import traceback
        traceback.print_exc()

def step_by_step_debug():
    """Debug passo a passo"""
    print("\n🔍 DEBUG PASSO A PASSO")
    print("="*50)
    
    print("\nVamos analisar o crawler linha por linha...")
    
    # Abre o arquivo e mostra estrutura
    with open('simple_crawler.py', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    print(f"\nArquivo tem {len(lines)} linhas")
    print("\nPrincipais funções:")
    
    func_lines = []
    for i, line in enumerate(lines, 1):
        if line.strip().startswith('def '):
            func_name = line.split('def ')[1].split('(')[0]
            func_lines.append((i, func_name))
            print(f"  Linha {i:3}: {func_name}")
    
    print("\nEscolha uma função para analisar:")
    for idx, (line_num, func_name) in enumerate(func_lines, 1):
        print(f"  {idx}. {func_name} (linha {line_num})")
    
    try:
        choice = int(input("\nNúmero da função: ")) - 1
        if 0 <= choice < len(func_lines):
            line_num, func_name = func_lines[choice]
            
            print(f"\n{'='*50}")
            print(f"ANALISANDO: {func_name} (linha {line_num})")
            print(f"{'='*50}")
            
            # Mostra a função com contexto
            start = max(0, line_num - 3)
            end = min(len(lines), line_num + 15)
            
            print("\nCódigo:")
            for i in range(start, end):
                prefix = ">>>" if i == line_num - 1 else "   "
                print(f"{i+1:4}{prefix} {lines[i].rstrip()}")
            
            # Analisa a função
            print(f"\n📝 Análise da função {func_name}:")
            if func_name == "extract_auction_data":
                print("   - Extrai dados de leilão do HTML")
                print("   - Usa BeautifulSoup para parse")
                print("   - Busca preços com regex")
                print("   - Extrai título, descrição, imagem")
            elif func_name == "crawl_page":
                print("   - Método principal do crawling")
                print("   - Controla profundidade")
                print("   - Usa threads para paralelismo")
                print("   - Gerencia URLs visitadas")
            
    except:
        print("Seleção inválida")

def main():
    """Menu principal de debug"""
    print("\nEscolha o modo de debug:")
    print("1. Teste básico das funções (recomendado)")
    print("2. Debug passo a passo do código")
    print("3. Executar crawler com logs detalhados")
    print("4. Debug interativo com pdb")
    print("5. Sair")
    
    choice = input("\nOpção (1-5): ").strip()
    
    if choice == "1":
        test_basic_functions()
    elif choice == "2":
        step_by_step_debug()
    elif choice == "3":
        run_with_logs()
    elif choice == "4":
        run_with_pdb()
    elif choice == "5":
        print("Saindo...")
        return
    else:
        print("Opção inválida!")

def run_with_logs():
    """Executa com logs detalhados"""
    print("\n📝 EXECUTANDO COM LOGS DETALHADOS")
    
    # Cria uma versão com logging
    import logging
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    
    from simple_crawler import MiniArremateCrawler
    
    crawler = MiniArremateCrawler()
    print("Crawler criado. Executando em https://httpbin.org...")
    crawler.run(["https://httpbin.org"], max_depth=0)

def run_with_pdb():
    """Executa com pdb (debugger interativo)"""
    print("\n🐛 EXECUTANDO COM PDB (DEBUGGER)")
    print("Comandos do pdb:")
    print("  n (next)      - Próxima linha")
    print("  s (step)      - Entra na função")
    print("  c (continue)  - Continua execução")
    print("  l (list)      - Mostra código")
    print("  p variável    - Mostra valor")
    print("  q (quit)      - Sair")
    
    input("\nPressione Enter para iniciar (o código vai pausar na primeira linha)...")
    
    import pdb
    import simple_crawler
    
    # Inicia o debugger
    pdb.run('simple_crawler.main()')

if __name__ == "__main__":
    main()