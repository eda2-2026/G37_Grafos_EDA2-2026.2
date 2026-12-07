# G37_Grafos_EDA2-2026.2
Repositório dedicado ao Trabalho 4 de Estruturas de Dados 2 do 2º semestre de 2026.

## Qual a ideia?

Uma mini Netflix (**G37FLIX**), com 40 filmes do IMDb, que usa **busca em largura (BFS)** num grafo para recomendar filmes com atores, gêneros, diretores ou títulos parecidos.

## Apresentação

[![Apresentação do projeto](https://img.youtube.com/vi/pUpu2M3TNr8/maxresdefault.jpg)](https://youtu.be/pUpu2M3TNr8)

## Como o grafo é montado

- **Vértice:** cada filme.
- **Aresta:** liga dois filmes que têm pelo menos uma destas coisas em comum:
  - o mesmo **diretor**;
  - um **ator** em comum;
  - **2 ou mais gêneros** em comum;
  - uma **palavra importante do título** em comum (ex.: "Batman", "Cavaleiro").
- **Representação:** lista de adjacência (`dict` de id → lista de vizinhos), guardando também o motivo de cada aresta.
- O grafo é **não direcionado** e **sem pesos**.

## Onde entra a BFS

| Funcionalidade | Como a BFS é usada |
|---|---|
| Recomendações na página do filme | BFS a partir do filme, até o nível 3. Nível 1 = vizinhos diretos, nível 2 = vizinhos dos vizinhos... |
| "Qual a ligação com outro filme?" | BFS sem limite + vetor de pais → **menor caminho** entre dois filmes |
| Página "Ver grafo" | BFS em cada vértice não visitado para contar os **componentes conexos** |

Complexidade da BFS: **O(V + E)**. Construção do grafo: **O(V²)** (compara todos os pares).

## Estrutura do projeto

```
├── app.py              # Flask + BFS (rotas e algoritmo)
├── grafo.py            # catálogo de filmes e construção do grafo (lista de adjacência)
├── requirements.txt
├── static/
│   └── style.css       # visual estilo streaming
└── templates/
    ├── base.html       # topo, busca e rodapé
    ├── _card.html      # "capa" de um filme
    ├── index.html      # página inicial (fileiras por gênero)
    ├── filme.html      # detalhes + recomendações da BFS
    ├── busca.html      # resultados da busca
    ├── caminho.html    # menor caminho entre dois filmes
    └── grafo.html      # lista de adjacência e estatísticas
```

## Como rodar

```bash
pip install -r requirements.txt
python app.py
```

Depois é só abrir http://127.0.0.1:5000 no navegador.

Para ver o grafo no terminal: `python grafo.py`
