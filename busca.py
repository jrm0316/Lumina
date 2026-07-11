def buscar_palavra(textos, palavra):

    resultados = []

    palavra = palavra.lower()

    for trecho in textos:

        texto = trecho["texto"]

        if palavra in texto.lower():

            resultados.append(
                {
                    "inicio": trecho["inicio"],
                    "texto": texto
                }
            )

    return resultados