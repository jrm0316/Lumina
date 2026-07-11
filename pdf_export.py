from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)


def gerar_pdf(texto, nome_arquivo):

    pdf = SimpleDocTemplate(
        nome_arquivo
    )

    estilos = getSampleStyleSheet()

    conteudo = []

    for linha in texto.split("\n"):

        conteudo.append(
            Paragraph(
                linha,
                estilos["BodyText"]
            )
        )

        conteudo.append(
            Spacer(1, 6)
        )

    pdf.build(
        conteudo
    )

    return nome_arquivo