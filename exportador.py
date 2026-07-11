from docx import Document

def gerar_docx(texto):

    caminho = "material_estudo.docx"

    doc = Document()

    doc.add_heading(
        "Material de Estudo",
        level=1
    )

    doc.add_paragraph(
        texto
    )

    doc.save(
        caminho
    )

    return caminho

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

def gerar_pdf(texto):

    caminho = "material_estudo.pdf"

    doc = SimpleDocTemplate(
        caminho
    )

    estilos = getSampleStyleSheet()

    elementos = []

    elementos.append(
        Paragraph(
            "Material de Estudo",
            estilos["Title"]
        )
    )

    elementos.append(
        Spacer(1, 12)
    )

    elementos.append(
        Paragraph(
            texto.replace(
                "\n",
                "<br/>"
            ),
            estilos["BodyText"]
        )
    )

    doc.build(elementos)

    return caminho
