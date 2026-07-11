from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

def gerar_certificado(
    nome,
    curso,
    arquivo="certificado.pdf"
):

    doc = SimpleDocTemplate(
        arquivo
    )

    styles = getSampleStyleSheet()

    elementos = []

    elementos.append(
        Paragraph(
            "CERTIFICADO",
            styles["Title"]
        )
    )

    elementos.append(
        Spacer(1, 30)
    )

    elementos.append(
        Paragraph(
            f"Certificamos que <b>{nome}</b>",
            styles["Heading2"]
        )
    )

    elementos.append(
        Spacer(1, 15)
    )

    elementos.append(
        Paragraph(
            f"concluiu os estudos do conteúdo:",
            styles["BodyText"]
        )
    )

    elementos.append(
        Spacer(1, 15)
    )

    elementos.append(
        Paragraph(
            f"<b>{curso}</b>",
            styles["Heading2"]
        )
    )

    doc.build(
        elementos
    )

    return arquivo