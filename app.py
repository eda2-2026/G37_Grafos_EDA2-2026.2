"""
app.py
------
Servidor Flask da mini Netflix + algoritmo BFS (busca em largura).

Para rodar:
    pip install -r requirements.txt
    python app.py
e abrir http://127.0.0.1:5000
"""

import random
from collections import deque

from flask import Flask, abort, redirect, render_template, request

from grafo import FILMES, FILMES_POR_ID, GRAFO, contar_arestas, normalizar


# ============================================================
# 1. BFS - BUSCA EM LARGURA
# ============================================================

def bfs(grafo, origem, nivel_maximo=None):
    """
    Percorre o grafo em largura a partir de `origem`.

    Usa uma FILA (deque): primeiro visita todos os vizinhos diretos (nivel 1),
    depois os vizinhos dos vizinhos (nivel 2), e assim por diante.

    Retorna:
        ordem     -> lista de ids na ordem em que foram descobertos (sem a origem)
        distancia -> dict id -> nivel (quantas arestas ate a origem)
        pai       -> dict id -> (id_do_pai, motivos da aresta)  (para montar o caminho)
    """
    visitados = {origem}
    distancia = {origem: 0}
    pai = {origem: None}
    fila = deque([origem])
    ordem = []

    while fila:
        atual = fila.popleft()

        # se ja chegou no nivel maximo, nao expande mais esse vertice
        if nivel_maximo is not None and distancia[atual] >= nivel_maximo:
            continue

        for vizinho, motivos in grafo[atual]:
            if vizinho not in visitados:
                visitados.add(vizinho)
                distancia[vizinho] = distancia[atual] + 1
                pai[vizinho] = (atual, motivos)
                fila.append(vizinho)
                ordem.append(vizinho)

    return ordem, distancia, pai


def montar_caminho(pai, destino):
    """
    Volta do destino ate a origem seguindo o `pai` de cada vertice.
    Retorna lista de passos: [(id, motivos_para_chegar_nele), ...] da origem ao destino.
    """
    caminho = []
    atual = destino
    while pai[atual] is not None:
        anterior, motivos = pai[atual]
        caminho.append((atual, motivos))
        atual = anterior
    caminho.append((atual, []))  # a origem
    caminho.reverse()
    return caminho


# ============================================================
# 2. FLASK - PAGINA INICIAL
# ============================================================

app = Flask(__name__)

NIVEL_MAXIMO_RECOMENDACAO = 3


@app.route("/")
def index():
    destaque = random.choice(FILMES)

    em_alta = sorted(FILMES, key=lambda f: f["nota"], reverse=True)[:10]

    # uma "fileira" para cada genero que tenha pelo menos 3 filmes
    generos = sorted({g for f in FILMES for g in f["generos"]})
    fileiras = []
    for genero in generos:
        filmes_do_genero = [f for f in FILMES if genero in f["generos"]]
        if len(filmes_do_genero) >= 3:
            fileiras.append((genero, filmes_do_genero))

    return render_template("index.html", destaque=destaque, em_alta=em_alta, fileiras=fileiras)


# ============================================================
# 3. PAGINA DO FILME (RECOMENDACOES COM BFS)
# ============================================================

@app.route("/filme/<int:id_filme>")
def filme(id_filme):
    if id_filme not in FILMES_POR_ID:
        abort(404)

    ordem, distancia, pai = bfs(GRAFO, id_filme, NIVEL_MAXIMO_RECOMENDACAO)

    # agrupa os filmes encontrados por nivel: {1: [...], 2: [...], 3: [...]}
    niveis = {}
    for id_vizinho in ordem:
        nivel = distancia[id_vizinho]
        caminho = montar_caminho(pai, id_vizinho)
        niveis.setdefault(nivel, []).append({
            "filme": FILMES_POR_ID[id_vizinho],
            "motivos": caminho[-1][1],                      # motivos da ultima aresta
            "via": [FILMES_POR_ID[i]["titulo"] for i, _ in caminho[1:-1]],  # filmes no meio
        })

    outros_filmes = sorted((f for f in FILMES if f["id"] != id_filme), key=lambda f: f["titulo"])

    return render_template(
        "filme.html",
        filme=FILMES_POR_ID[id_filme],
        grau=len(GRAFO[id_filme]),
        niveis=niveis,
        total_encontrados=len(ordem),
        outros_filmes=outros_filmes,
    )


if __name__ == "__main__":
    app.run(debug=True)
