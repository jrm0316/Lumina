from wordcloud import WordCloud
import matplotlib.pyplot as plt


def gerar_wordcloud(textos):

    texto_completo = " ".join(
        [t["texto"] for t in textos]
    )

    wordcloud = WordCloud(
        width=1200,
        height=600,
        background_color="white"
    ).generate(texto_completo)

    return wordcloud