from rank_bm25 import BM25Okapi

def criar_bm25(textos):

    corpus = [
        t["texto"].lower().split()
        for t in textos
    ]

    return BM25Okapi(corpus)

def buscar_bm25(
    pergunta,
    textos,
    bm25,
    top_k=5
):

    tokens = pergunta.lower().split()

    scores = bm25.get_scores(tokens)

    ranking = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
)

    return [
        textos[i]
        for i in ranking[:top_k]
]