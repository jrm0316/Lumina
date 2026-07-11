from pathlib import Path


class GeradorResumo:

    def __init__(self, llm):
        self.llm = llm

    def salvar_resumo(self, resumo):

        pasta = Path("cache/resumos")
        pasta.mkdir(parents=True, exist_ok=True)

        arquivo = pasta / "resumo_simples.txt"

        arquivo.write_text(
            resumo,
            encoding="utf-8"
        )

    def gerar_resumo_simples(self, texto):

        prompt = f"""
Explique o conteúdo abaixo de forma simples.

Responda em português.

Use linguagem acessível.

Transcrição:

{texto}
"""

        resumo = self.llm.invoke(prompt)

        self.salvar_resumo(resumo)

        return resumo