"""
app.py
------
Servidor Flask da mini Netflix + algoritmo BFS (busca em largura).

Para rodar:
    pip install -r requirements.txt
    python app.py
e abrir http://127.0.0.1:5000
"""

from collections import deque

from grafo import GRAFO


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
