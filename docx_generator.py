from docx import Document

def gerar_docx(texto, nome_arquivo):

    doc = Document()

    doc.add_heading(
        'Material Gerado',
        level=1
    )

    doc.add_paragraph(texto)

    doc.save(nome_arquivo)

    return nome_arquivo