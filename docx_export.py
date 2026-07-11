from docx import Document


def gerar_docx(
    texto,
    nome_arquivo
):

    documento = Document()

    documento.add_paragraph(
        texto
    )

    documento.save(
        nome_arquivo
    )

    return nome_arquivo