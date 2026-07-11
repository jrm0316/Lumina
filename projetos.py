import json
import os

ARQUIVO = "projetos.json"


def salvar_projeto(nome):

    projetos = []

    if os.path.exists(ARQUIVO):

        with open(
            ARQUIVO,
            "r",
            encoding="utf-8"
        ) as f:

            projetos = json.load(f)

    projetos.append(nome)

    with open(
        ARQUIVO,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            projetos,
            f,
            ensure_ascii=False,
            indent=4
        )


def carregar_projetos():

    if not os.path.exists(
        ARQUIVO
    ):
        return []

    with open(
        ARQUIVO,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)