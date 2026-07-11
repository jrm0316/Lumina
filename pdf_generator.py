from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

def gerar_pdf(
    conteudo,
    arquivo="material_estudo.pdf"
):

    doc = SimpleDocTemplate(
        arquivo
    )

    styles = getSampleStyleSheet()

    elementos = []

    elementos.append(
        Paragraph(
            "Material de Estudo",
            styles["Title"]
        )
    )

    elementos.append(
        Spacer(1, 12)
    )

    elementos.append(
        Paragraph(
            conteudo.replace(
                "\n",
                "<br/>"
            ),
            styles["BodyText"]
        )
    )

    doc.build(
        elementos
    )

    return arquivo