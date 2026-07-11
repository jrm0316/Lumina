from collections import Counter
import pandas as pd
from wordcloud import WordCloud
from collections import Counter
import pandas as pd

def palavras_mais_frequentes(textos):

    palavras = []

    for t in textos:

        palavras.extend(
            t["texto"].lower().split()
        )

    contador = Counter(
        palavras
    )

    dados = contador.most_common(10)

    return pd.DataFrame(
        dados,
        columns=[
            "Palavra",
            "Quantidade"
        ]
    )

def gerar_wordcloud(textos):

    texto = " ".join([
        t["texto"]
        for t in textos
    ])

    wc = WordCloud(
        width=1200,
        height=600
    ).generate(texto)

    return wc

def top_20_palavras(textos):

    palavras = []

    for t in textos:

        palavras.extend(
            t["texto"].lower().split()
        )

    contador = Counter(
        palavras
    )

    return pd.DataFrame(

        contador.most_common(20),

        columns=[
            "Palavra",
            "Quantidade"
        ]
    )

def tamanho_trechos(textos):

    dados = []

    for t in textos:

        dados.append(
            len(
                t["texto"].split()
            )
        )

    return pd.DataFrame(
        dados,
        columns=["Palavras"]
    )