import random
from collections import deque

from flask import Flask, abort, redirect, render_template, request

from grafo import FILMES, FILMES_POR_ID, GRAFO, contar_arestas, normalizar


def bfs(grafo, origem, nivel_maximo=None):
    visitados = {origem}
    distancia = {origem: 0}
    pai = {origem: None}
    fila = deque([origem])
    ordem = []

    while fila:
        atual = fila.popleft()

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
    caminho = []
    atual = destino
    while pai[atual] is not None:
        anterior, motivos = pai[atual]
        caminho.append((atual, motivos))
        atual = anterior
    caminho.append((atual, []))
    caminho.reverse()
    return caminho


def componentes_conexos(grafo):
    visitados = set()
    componentes = []
    for vertice in grafo:
        if vertice not in visitados:
            ordem, _, _ = bfs(grafo, vertice)
            grupo = [vertice] + ordem
            visitados.update(grupo)
            componentes.append(grupo)
    return componentes


app = Flask(__name__)

NIVEL_MAXIMO_RECOMENDACAO = 3


@app.route("/")
def index():
    destaque = random.choice(FILMES)

    em_alta = sorted(FILMES, key=lambda f: f["nota"], reverse=True)[:10]

    generos = sorted({g for f in FILMES for g in f["generos"]})
    fileiras = []
    for genero in generos:
        filmes_do_genero = [f for f in FILMES if genero in f["generos"]]
        if len(filmes_do_genero) >= 3:
            fileiras.append((genero, filmes_do_genero))

    return render_template("index.html", destaque=destaque, em_alta=em_alta, fileiras=fileiras)


@app.route("/filme/<int:id_filme>")
def filme(id_filme):
    if id_filme not in FILMES_POR_ID:
        abort(404)

    ordem, distancia, pai = bfs(GRAFO, id_filme, NIVEL_MAXIMO_RECOMENDACAO)

    niveis = {}
    for id_vizinho in ordem:
        nivel = distancia[id_vizinho]
        caminho = montar_caminho(pai, id_vizinho)
        niveis.setdefault(nivel, []).append({
            "filme": FILMES_POR_ID[id_vizinho],
            "motivos": caminho[-1][1],
            "via": [FILMES_POR_ID[i]["titulo"] for i, _ in caminho[1:-1]],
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


@app.route("/buscar")
def buscar():
    termo = request.args.get("q", "").strip()
    if not termo:
        return redirect("/")

    termo_normalizado = normalizar(termo)
    resultados = []
    for f in FILMES:
        textos = [f["titulo"], f["original"], f["diretor"]] + f["atores"]
        if any(termo_normalizado in normalizar(t) for t in textos):
            resultados.append(f)

    if len(resultados) == 1:
        return redirect(f"/filme/{resultados[0]['id']}")

    return render_template("busca.html", termo=termo, resultados=resultados)


@app.route("/caminho")
def caminho():
    origem = request.args.get("origem", type=int)
    destino = request.args.get("destino", type=int)
    if origem not in FILMES_POR_ID or destino not in FILMES_POR_ID:
        abort(404)

    _, distancia, pai = bfs(GRAFO, origem)

    passos = None
    if destino in distancia:
        passos = [(FILMES_POR_ID[i], motivos) for i, motivos in montar_caminho(pai, destino)]

    return render_template(
        "caminho.html",
        origem=FILMES_POR_ID[origem],
        destino=FILMES_POR_ID[destino],
        passos=passos,
    )


@app.route("/grafo")
def ver_grafo():
    linhas = []
    for f in FILMES:
        vizinhos = [FILMES_POR_ID[v] for v, _ in GRAFO[f["id"]]]
        linhas.append({"filme": f, "vizinhos": vizinhos})

    vertices = len(GRAFO)
    arestas = contar_arestas(GRAFO)
    componentes = componentes_conexos(GRAFO)

    return render_template(
        "grafo.html",
        linhas=linhas,
        vertices=vertices,
        arestas=arestas,
        grau_medio=round(2 * arestas / vertices, 1),
        qtd_componentes=len(componentes),
    )


if __name__ == "__main__":
    app.run(debug=True)
