import json
import os

ARQUIVO = "historico_estudos.json"


def salvar_estudo(nome):

    historico = carregar_estudos()

    historico.append(nome)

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


def carregar_estudos():

    if not os.path.exists(ARQUIVO):
        return []

    with open(
        ARQUIVO,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)