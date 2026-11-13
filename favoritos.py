import json
import os

ARQUIVO = "favoritos.json"


def salvar_favorito(favorito):

    favoritos = carregar_favoritos()

    favoritos.append(favorito)

    with open(
        ARQUIVO,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            favoritos,
            f,
            ensure_ascii=False,
            indent=4
        )


def carregar_favoritos():

    if not os.path.exists(ARQUIVO):
        return []

    with open(
        ARQUIVO,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)