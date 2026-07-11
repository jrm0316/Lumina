import json
import os

PASTA_CACHE = "cache_respostas"

def carregar_respostas(video_id):

    os.makedirs(PASTA_CACHE, exist_ok=True)

    arquivo = f"{PASTA_CACHE}/{video_id}.json"

    if not os.path.exists(arquivo):
        return {}

    with open(
        arquivo,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)

def salvar_resposta(
    video_id,
    pergunta,
    resposta
):

    respostas = carregar_respostas(
        video_id
    )

    respostas[
        pergunta.lower().strip()
    ] = resposta

    arquivo = f"{PASTA_CACHE}/{video_id}.json"

    with open(
        arquivo,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            respostas,
            f,
            ensure_ascii=False,
            indent=4
        )

def buscar_resposta_cache(
    video_id,
    pergunta
):

    respostas = carregar_respostas(
        video_id
    )

    return respostas.get(
        pergunta.lower().strip()
    )