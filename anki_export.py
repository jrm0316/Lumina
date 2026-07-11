def gerar_anki(texto, nome_arquivo):

    linhas = texto.split("\n")

    cards = []

    pergunta = ""
    resposta = ""

    lendo_pergunta = False
    lendo_resposta = False

    for linha in linhas:

        linha = linha.strip()

        if "PERGUNTA:" in linha:

            if pergunta and resposta:

                cards.append(
                    f"{pergunta}\t{resposta}"
                )

            pergunta = ""
            resposta = ""

            lendo_pergunta = True
            lendo_resposta = False

            continue

        if "RESPOSTA:" in linha:

            lendo_pergunta = False
            lendo_resposta = True

            continue

        if lendo_pergunta:

            pergunta += linha + " "

        if lendo_resposta:

            resposta += linha + " "

    if pergunta and resposta:

        cards.append(
            f"{pergunta}\t{resposta}"
        )

    with open(
        nome_arquivo,
        "w",
        encoding="utf-8"
    ) as f:

        for card in cards:

            f.write(card + "\n")

    return nome_arquivo