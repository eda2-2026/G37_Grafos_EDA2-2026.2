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
]
