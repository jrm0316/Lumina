def gerar_contexto_temporal(textos):

    linhas = []

    for t in textos:

        minutos = int(
            t["inicio"] // 60
        )

        segundos = int(
            t["inicio"] % 60
        )

        linhas.append(
            f"{minutos:02}:{segundos:02} "
            f"{t['texto']}"
        )

    return "\n".join(
        linhas
    )