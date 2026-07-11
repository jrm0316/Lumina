import faiss
import numpy as np
import pickle
import hashlib
import os
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')


# =========================
# EMBEDDINGS
# =========================

def gerar_embeddings(textos):
    return model.encode(textos)


# =========================
# CRIAR ÍNDICE
# =========================

def criar_indice(embeddings):
    embeddings = np.array(embeddings).astype("float32")
    dim = embeddings.shape[1]

    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)

    return index

# =========================
# BUSCA
# =========================

def buscar(query, textos, index, k=5):

    query_embedding = model.encode([query])
    query_embedding = np.array(
        query_embedding
    ).astype("float32")

    distancias, indices = index.search(
        query_embedding,
        k
    )

    resultados = []

    for distancia, idx in zip(
        distancias[0],
        indices[0]
    ):

        if distancia < 1.0:
            resultados.append(
                textos[idx]
            )

    return resultados
# =========================
# CACHE INTELIGENTE (SALVAR)
# =========================

def salvar_cache(index, embeddings, textos, video_id):
    os.makedirs("cache", exist_ok=True)

    cache_file = f"cache/{video_id}.pkl"

    with open(cache_file, "wb") as f:

        pickle.dump(
            {
                "index": index,
                "embeddings": embeddings,
                "textos": textos
            },
            f
        )


# =========================
# CACHE INTELIGENTE (CARREGAR)
# =========================

def carregar_cache(video_id):
    cache_file = f"cache/{video_id}.pkl"

    if not os.path.exists(cache_file):

        return None, None, None

    with open(cache_file, "rb") as f:

        dados = pickle.load(f)

    return (
        dados["index"],
        dados["embeddings"],
        dados["textos"]
    )


def gerar_id_video(caminho_arquivo):

    nome = os.path.basename(
        caminho_arquivo
    )

    return hashlib.md5(
        nome.encode()
    ).hexdigest()