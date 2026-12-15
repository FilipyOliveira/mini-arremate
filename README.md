# Mini Arremate

Protótipo de portal para encontrar imóveis de leilão. A ideia é reunir em um só lugar os imóveis de diferentes leiloeiros e mostrar, logo na listagem, o que o investidor precisa para decidir se vale abrir o anúncio: preço, desconto e datas das praças.

> Status: protótipo em desenvolvimento. A interface usa dados de exemplo enquanto a coleta automática (crawler) e a ligação com a API são concluídas.

## O problema

Quem investe em imóveis de leilão precisa acompanhar vários sites de leiloeiros, cada um com um formato diferente. Comparar oportunidades exige abrir anúncio por anúncio para descobrir o valor da 1ª e da 2ª praça e quanto o lance está abaixo do valor do imóvel.

## A solução proposta

Um catálogo único, com a informação de decisão em primeiro plano:

- **Listagem em cards** com foto, tipo do imóvel, endereço e o percentual de desconto em destaque.
- **1ª e 2ª praça lado a lado**, com data e valor de cada uma, para comparar sem abrir o anúncio.
- **Página de detalhes** do imóvel com valor, lance inicial e dados do leilão.
- **Coleta automática** dos anúncios por crawler, gravados em banco e servidos por API.

## Decisões de interface

- **Hierarquia pela decisão do usuário:** o valor e o desconto são os maiores elementos do card, porque são o primeiro filtro de quem investe. Endereço e datas vêm em seguida, em tamanho menor.
- **Cores com significado:** verde para valores em reais e azul para o desconto, para que o olho encontre cada informação sem ler o card inteiro.
- **Grade responsiva:** 1 coluna no celular, 2 no tablet e 3 no desktop.
- **Acessibilidade:** o card inteiro é clicável e também funciona pelo teclado (Enter ou Espaço), com texto alternativo nas imagens.
- **Navegação de portal imobiliário:** menu com busca de imóveis, Imóveis Caixa, financiamento e leiloeiros parceiros, além de chamada clara para cadastro.

## Arquitetura

```
crawler (Python)  ──POST──▶  backend (Node.js + Express)  ──▶  PostgreSQL
                                     ▲
frontend (React)  ───GET─────────────┘
```

| Parte | Tecnologias | O que faz |
| --- | --- | --- |
| `frontend/` | React, Vite, Tailwind CSS | Listagem e detalhes dos imóveis |
| `backend/` | Node.js, Express, PostgreSQL | API REST de leilões |
| `crawler/` | Python, Requests, BeautifulSoup | Coleta e envio dos anúncios à API |
| `docker-compose.yml` | Docker | Sobe banco, API, frontend e crawler juntos |

### Endpoints da API

| Método | Rota | Descrição |
| --- | --- | --- |
| GET | `/health` | Verifica se a API está no ar |
| GET | `/auctions` | Lista os leilões, do mais recente para o mais antigo |
| GET | `/auctions/:id` | Retorna um leilão |
| POST | `/auctions` | Cadastra um leilão (título, valor inicial, link, imagem e status) |

## Como rodar

Com Docker instalado, na raiz do projeto:

```bash
docker compose up --build
```

- Frontend: http://localhost:5173
- API: http://localhost:3000

## Próximos passos

- Ligar a listagem e os detalhes à API, no lugar dos dados de exemplo.
- Ativar os filtros por status do leilão (aberto ou encerrado), por tipo de imóvel e por faixa de preço.
- Concluir o crawler para os sites dos leiloeiros parceiros.
- Testar a listagem com investidores para validar quais informações precisam aparecer no card.

## Autor

Filipy Rosa de Oliveira · [LinkedIn](https://www.linkedin.com/in/filipy-rosa-de-oliveira-7833b4167)
