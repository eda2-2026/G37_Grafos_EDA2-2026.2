"""
grafo.py
--------
Monta o grafo de filmes usando LISTA DE ADJACENCIA.

- Cada FILME e um VERTICE (no) do grafo.
- Dois filmes ganham uma ARESTA quando tem algo em comum:
    * o mesmo diretor;
    * pelo menos um ator em comum;
    * pelo menos 2 generos em comum;
    * uma palavra importante do titulo em comum (ex: "Batman").

O grafo e NAO DIRECIONADO: se A e parecido com B, B tambem e parecido com A.
"""

import unicodedata


# ============================================================
# 1. CATALOGO DE FILMES (dados tirados do IMDb, notas aproximadas)
# ============================================================

FILMES = [
    {"id": 1, "titulo": "Batman Begins", "original": "Batman Begins", "ano": 2005, "nota": 8.2,
     "diretor": "Christopher Nolan", "generos": ["Ação", "Aventura", "Crime"],
     "atores": ["Christian Bale", "Michael Caine", "Liam Neeson", "Gary Oldman", "Morgan Freeman", "Cillian Murphy"]},
    {"id": 2, "titulo": "Batman: O Cavaleiro das Trevas", "original": "The Dark Knight", "ano": 2008, "nota": 9.0,
     "diretor": "Christopher Nolan", "generos": ["Ação", "Crime", "Drama"],
     "atores": ["Christian Bale", "Heath Ledger", "Michael Caine", "Gary Oldman", "Morgan Freeman", "Cillian Murphy"]},
    {"id": 3, "titulo": "Batman: O Cavaleiro das Trevas Ressurge", "original": "The Dark Knight Rises", "ano": 2012, "nota": 8.4,
     "diretor": "Christopher Nolan", "generos": ["Ação", "Drama"],
     "atores": ["Christian Bale", "Tom Hardy", "Anne Hathaway", "Joseph Gordon-Levitt", "Michael Caine", "Morgan Freeman"]},
    {"id": 4, "titulo": "A Origem", "original": "Inception", "ano": 2010, "nota": 8.8,
     "diretor": "Christopher Nolan", "generos": ["Ação", "Aventura", "Ficção Científica"],
     "atores": ["Leonardo DiCaprio", "Joseph Gordon-Levitt", "Tom Hardy", "Michael Caine", "Cillian Murphy"]},
    {"id": 5, "titulo": "Interestelar", "original": "Interstellar", "ano": 2014, "nota": 8.7,
     "diretor": "Christopher Nolan", "generos": ["Aventura", "Drama", "Ficção Científica"],
     "atores": ["Matthew McConaughey", "Anne Hathaway", "Jessica Chastain", "Michael Caine", "Matt Damon"]},
    {"id": 6, "titulo": "O Grande Truque", "original": "The Prestige", "ano": 2006, "nota": 8.5,
     "diretor": "Christopher Nolan", "generos": ["Drama", "Mistério", "Ficção Científica"],
     "atores": ["Christian Bale", "Hugh Jackman", "Michael Caine", "Scarlett Johansson"]},
    {"id": 7, "titulo": "O Lobo de Wall Street", "original": "The Wolf of Wall Street", "ano": 2013, "nota": 8.2,
     "diretor": "Martin Scorsese", "generos": ["Biografia", "Comédia", "Crime"],
     "atores": ["Leonardo DiCaprio", "Jonah Hill", "Margot Robbie", "Matthew McConaughey"]},
    {"id": 8, "titulo": "Ilha do Medo", "original": "Shutter Island", "ano": 2010, "nota": 8.2,
     "diretor": "Martin Scorsese", "generos": ["Mistério", "Suspense"],
     "atores": ["Leonardo DiCaprio", "Mark Ruffalo", "Ben Kingsley", "Michelle Williams"]},
    {"id": 9, "titulo": "Os Infiltrados", "original": "The Departed", "ano": 2006, "nota": 8.5,
     "diretor": "Martin Scorsese", "generos": ["Crime", "Drama", "Suspense"],
     "atores": ["Leonardo DiCaprio", "Matt Damon", "Jack Nicholson", "Mark Wahlberg"]},
    {"id": 10, "titulo": "Titanic", "original": "Titanic", "ano": 1997, "nota": 7.9,
     "diretor": "James Cameron", "generos": ["Drama", "Romance"],
     "atores": ["Leonardo DiCaprio", "Kate Winslet", "Billy Zane", "Bill Paxton"]},
    {"id": 11, "titulo": "Avatar", "original": "Avatar", "ano": 2009, "nota": 7.9,
     "diretor": "James Cameron", "generos": ["Ação", "Aventura", "Ficção Científica"],
     "atores": ["Sam Worthington", "Zoe Saldana", "Sigourney Weaver", "Stephen Lang"]},
    {"id": 12, "titulo": "Aliens, o Resgate", "original": "Aliens", "ano": 1986, "nota": 8.4,
     "diretor": "James Cameron", "generos": ["Ação", "Aventura", "Ficção Científica"],
     "atores": ["Sigourney Weaver", "Michael Biehn", "Bill Paxton", "Lance Henriksen"]},
    {"id": 13, "titulo": "O Exterminador do Futuro", "original": "The Terminator", "ano": 1984, "nota": 8.1,
     "diretor": "James Cameron", "generos": ["Ação", "Ficção Científica"],
     "atores": ["Arnold Schwarzenegger", "Linda Hamilton", "Michael Biehn"]},
    {"id": 14, "titulo": "Pulp Fiction: Tempo de Violência", "original": "Pulp Fiction", "ano": 1994, "nota": 8.9,
     "diretor": "Quentin Tarantino", "generos": ["Crime", "Drama"],
     "atores": ["John Travolta", "Uma Thurman", "Samuel L. Jackson", "Bruce Willis"]},
    {"id": 15, "titulo": "Django Livre", "original": "Django Unchained", "ano": 2012, "nota": 8.5,
     "diretor": "Quentin Tarantino", "generos": ["Drama", "Faroeste"],
     "atores": ["Jamie Foxx", "Christoph Waltz", "Leonardo DiCaprio", "Samuel L. Jackson", "Kerry Washington"]},
    {"id": 16, "titulo": "Bastardos Inglórios", "original": "Inglourious Basterds", "ano": 2009, "nota": 8.4,
     "diretor": "Quentin Tarantino", "generos": ["Aventura", "Drama", "Guerra"],
     "atores": ["Brad Pitt", "Christoph Waltz", "Mélanie Laurent", "Diane Kruger"]},
    {"id": 17, "titulo": "Era Uma Vez em... Hollywood", "original": "Once Upon a Time in Hollywood", "ano": 2019, "nota": 7.6,
     "diretor": "Quentin Tarantino", "generos": ["Comédia", "Drama"],
     "atores": ["Leonardo DiCaprio", "Brad Pitt", "Margot Robbie", "Al Pacino"]},
    {"id": 18, "titulo": "Clube da Luta", "original": "Fight Club", "ano": 1999, "nota": 8.8,
     "diretor": "David Fincher", "generos": ["Drama"],
     "atores": ["Brad Pitt", "Edward Norton", "Helena Bonham Carter"]},
    {"id": 19, "titulo": "Seven: Os Sete Crimes Capitais", "original": "Se7en", "ano": 1995, "nota": 8.6,
     "diretor": "David Fincher", "generos": ["Crime", "Drama", "Mistério"],
     "atores": ["Brad Pitt", "Morgan Freeman", "Gwyneth Paltrow", "Kevin Spacey"]},
    {"id": 20, "titulo": "Um Sonho de Liberdade", "original": "The Shawshank Redemption", "ano": 1994, "nota": 9.3,
     "diretor": "Frank Darabont", "generos": ["Drama"],
     "atores": ["Tim Robbins", "Morgan Freeman", "Bob Gunton"]},
    {"id": 21, "titulo": "À Espera de um Milagre", "original": "The Green Mile", "ano": 1999, "nota": 8.6,
     "diretor": "Frank Darabont", "generos": ["Crime", "Drama", "Fantasia"],
     "atores": ["Tom Hanks", "Michael Clarke Duncan", "David Morse"]},
    {"id": 22, "titulo": "Forrest Gump: O Contador de Histórias", "original": "Forrest Gump", "ano": 1994, "nota": 8.8,
     "diretor": "Robert Zemeckis", "generos": ["Drama", "Romance"],
     "atores": ["Tom Hanks", "Robin Wright", "Gary Sinise"]},
    {"id": 23, "titulo": "O Resgate do Soldado Ryan", "original": "Saving Private Ryan", "ano": 1998, "nota": 8.6,
     "diretor": "Steven Spielberg", "generos": ["Drama", "Guerra"],
     "atores": ["Tom Hanks", "Matt Damon", "Tom Sizemore", "Vin Diesel"]},
    {"id": 24, "titulo": "Prenda-me Se For Capaz", "original": "Catch Me If You Can", "ano": 2002, "nota": 8.1,
     "diretor": "Steven Spielberg", "generos": ["Biografia", "Crime", "Drama"],
     "atores": ["Leonardo DiCaprio", "Tom Hanks", "Christopher Walken"]},
    {"id": 25, "titulo": "Jurassic Park: O Parque dos Dinossauros", "original": "Jurassic Park", "ano": 1993, "nota": 8.2,
     "diretor": "Steven Spielberg", "generos": ["Ação", "Aventura", "Ficção Científica"],
     "atores": ["Sam Neill", "Laura Dern", "Jeff Goldblum", "Samuel L. Jackson"]},
    {"id": 26, "titulo": "Perdido em Marte", "original": "The Martian", "ano": 2015, "nota": 8.0,
     "diretor": "Ridley Scott", "generos": ["Aventura", "Drama", "Ficção Científica"],
     "atores": ["Matt Damon", "Jessica Chastain", "Kristen Wiig", "Jeff Daniels"]},
    {"id": 27, "titulo": "Gladiador", "original": "Gladiator", "ano": 2000, "nota": 8.5,
     "diretor": "Ridley Scott", "generos": ["Ação", "Aventura", "Drama"],
     "atores": ["Russell Crowe", "Joaquin Phoenix", "Connie Nielsen"]},
    {"id": 28, "titulo": "Alien, o 8º Passageiro", "original": "Alien", "ano": 1979, "nota": 8.5,
     "diretor": "Ridley Scott", "generos": ["Terror", "Ficção Científica"],
     "atores": ["Sigourney Weaver", "Tom Skerritt", "John Hurt"]},
    {"id": 29, "titulo": "Coringa", "original": "Joker", "ano": 2019, "nota": 8.4,
     "diretor": "Todd Phillips", "generos": ["Crime", "Drama", "Suspense"],
     "atores": ["Joaquin Phoenix", "Robert De Niro", "Zazie Beetz"]},
    {"id": 30, "titulo": "Matrix", "original": "The Matrix", "ano": 1999, "nota": 8.7,
     "diretor": "Lana e Lilly Wachowski", "generos": ["Ação", "Ficção Científica"],
     "atores": ["Keanu Reeves", "Laurence Fishburne", "Carrie-Anne Moss"]},
    {"id": 31, "titulo": "John Wick: De Volta ao Jogo", "original": "John Wick", "ano": 2014, "nota": 7.4,
     "diretor": "Chad Stahelski", "generos": ["Ação", "Suspense"],
     "atores": ["Keanu Reeves", "Willem Dafoe", "Ian McShane"]},
    {"id": 32, "titulo": "Parasita", "original": "Parasite", "ano": 2019, "nota": 8.5,
     "diretor": "Bong Joon Ho", "generos": ["Drama", "Suspense"],
     "atores": ["Song Kang-ho", "Choi Woo-shik", "Park So-dam"]},
    {"id": 33, "titulo": "A Viagem de Chihiro", "original": "Spirited Away", "ano": 2001, "nota": 8.6,
     "diretor": "Hayao Miyazaki", "generos": ["Animação", "Aventura", "Família"],
     "atores": ["Rumi Hiiragi", "Miyu Irino"]},
    {"id": 34, "titulo": "Meu Amigo Totoro", "original": "My Neighbor Totoro", "ano": 1988, "nota": 8.1,
     "diretor": "Hayao Miyazaki", "generos": ["Animação", "Família", "Fantasia"],
     "atores": ["Noriko Hidaka", "Chika Sakamoto"]},
    {"id": 35, "titulo": "Toy Story", "original": "Toy Story", "ano": 1995, "nota": 8.3,
     "diretor": "John Lasseter", "generos": ["Animação", "Aventura", "Comédia"],
     "atores": ["Tom Hanks", "Tim Allen"]},
    {"id": 36, "titulo": "Cidade de Deus", "original": "Cidade de Deus", "ano": 2002, "nota": 8.6,
     "diretor": "Fernando Meirelles", "generos": ["Crime", "Drama"],
     "atores": ["Alexandre Rodrigues", "Leandro Firmino", "Matheus Nachtergaele", "Seu Jorge"]},
    {"id": 37, "titulo": "Tropa de Elite", "original": "Tropa de Elite", "ano": 2007, "nota": 8.0,
     "diretor": "José Padilha", "generos": ["Ação", "Crime", "Drama"],
     "atores": ["Wagner Moura", "Caio Junqueira", "André Ramiro"]},
    {"id": 38, "titulo": "Central do Brasil", "original": "Central do Brasil", "ano": 1998, "nota": 8.0,
     "diretor": "Walter Salles", "generos": ["Drama"],
     "atores": ["Fernanda Montenegro", "Vinícius de Oliveira", "Marília Pêra"]},
    {"id": 39, "titulo": "Ainda Estou Aqui", "original": "Ainda Estou Aqui", "ano": 2024, "nota": 8.2,
     "diretor": "Walter Salles", "generos": ["Biografia", "Drama"],
     "atores": ["Fernanda Torres", "Selton Mello", "Fernanda Montenegro"]},
    {"id": 40, "titulo": "O Auto da Compadecida", "original": "O Auto da Compadecida", "ano": 2000, "nota": 8.6,
     "diretor": "Guel Arraes", "generos": ["Aventura", "Comédia"],
     "atores": ["Matheus Nachtergaele", "Selton Mello", "Fernanda Montenegro"]},
]

# cor de cada "capa" (um tom de cor diferente para cada filme, ja que nao usamos imagens)
for filme in FILMES:
    filme["cor"] = (filme["id"] * 47) % 360

# dicionario para achar um filme pelo id em O(1)
FILMES_POR_ID = {filme["id"]: filme for filme in FILMES}


# ============================================================
# 2. FUNCOES AUXILIARES DE TEXTO
# ============================================================

# palavras que nao contam como "palavra importante" do titulo
PALAVRAS_IGNORADAS = {"para", "pelo", "pela", "como", "uma", "the", "dos", "das", "com"}


def normalizar(texto):
    """Deixa o texto minusculo e sem acentos. Ex: 'Ação' -> 'acao'."""
    texto = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in texto if unicodedata.category(c) != "Mn")


def palavras_do_titulo(titulo):
    """Retorna o conjunto de palavras 'importantes' do titulo (4+ letras)."""
    limpo = ""
    for c in normalizar(titulo):
        limpo += c if c.isalnum() else " "
    return {p for p in limpo.split() if len(p) >= 4 and p not in PALAVRAS_IGNORADAS}


# ============================================================
# 3. CONSTRUCAO DO GRAFO (LISTA DE ADJACENCIA)
# ============================================================

MIN_GENEROS_EM_COMUM = 2


def motivos_em_comum(a, b):
    """Lista os motivos que ligam o filme a ao filme b. Lista vazia = sem aresta."""
    motivos = []

    if a["diretor"] == b["diretor"]:
        motivos.append("Diretor: " + a["diretor"])

    for ator in a["atores"]:
        if ator in b["atores"]:
            motivos.append("Ator: " + ator)

    generos = [g for g in a["generos"] if g in b["generos"]]
    if len(generos) >= MIN_GENEROS_EM_COMUM:
        motivos.append("Gêneros: " + ", ".join(generos))

    palavras = palavras_do_titulo(a["titulo"]) & palavras_do_titulo(b["titulo"])
    if palavras:
        motivos.append("Título: " + ", ".join(sorted(palavras)))

    return motivos


def construir_grafo(filmes):
    """
    Monta a lista de adjacencia:
        grafo[id_do_filme] = [(id_do_vizinho, [motivos]), ...]
    Compara todos os pares de filmes -> O(n^2), tranquilo para 40 filmes.
    """
    grafo = {filme["id"]: [] for filme in filmes}

    for i in range(len(filmes)):
        for j in range(i + 1, len(filmes)):
            a, b = filmes[i], filmes[j]
            motivos = motivos_em_comum(a, b)
            if motivos:
                # grafo nao direcionado: adiciona nos dois sentidos
                grafo[a["id"]].append((b["id"], motivos))
                grafo[b["id"]].append((a["id"], motivos))

    return grafo


def contar_arestas(grafo):
    # cada aresta aparece duas vezes (A->B e B->A), por isso divide por 2
    return sum(len(vizinhos) for vizinhos in grafo.values()) // 2


GRAFO = construir_grafo(FILMES)


if __name__ == "__main__":
    # teste rapido: python grafo.py
    print("Vertices:", len(GRAFO))
    print("Arestas:", contar_arestas(GRAFO))
    print()
    for id_filme, vizinhos in GRAFO.items():
        nomes = [FILMES_POR_ID[v]["titulo"] for v, _ in vizinhos]
        print(f'{FILMES_POR_ID[id_filme]["titulo"]} ({len(vizinhos)}): {nomes}')
