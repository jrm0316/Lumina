import json
import os

ARQUIVO = "historico_videos.json"

def salvar_video(
    nome,
    idioma,
    palavras,
    duracao
):

    historico = []

    if os.path.exists(ARQUIVO):

        with open(
            ARQUIVO,
            "r",
            encoding="utf-8"
        ) as f:

            historico = json.load(f)

    registro = {
        "nome": nome,
        "idioma": idioma,
        "palavras": palavras,
        "duracao": duracao
    }

    historico.append(registro)

    with open(
        ARQUIVO,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            historico,
            f,
            ensure_ascii=False,
            indent=4
        )

def carregar_historico():

    if not os.path.exists(ARQUIVO):

        return []

    with open(
        ARQUIVO,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)