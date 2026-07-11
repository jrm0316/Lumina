from groq import Groq

client = Groq()

def gerar_quiz(contexto):

        prompt = f"""
    Com base no conteúdo abaixo:

    {contexto}

    Crie 10 questões de múltipla escolha.

    Formato obrigatório:

    Pergunta 1:

    A)
    B)
    C)
    D)
    E)

    Resposta Correta:

    Explique brevemente a resposta correta.

    Pergunta 2:

    A)
    B)
    C)
    D)
    E)

    Resposta Correta:

    E assim sucessivamente.

    As alternativas incorretas devem ser plausíveis.
    Responda em português.
    """

        response = client.chat.completions.create(

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            model="llama-3.3-70b-versatile"
        )

        return response.choices[0].message.content

def gerar_flashcards(contexto):

        prompt = f"""
    Com base no conteúdo abaixo:

    {contexto}

    Crie 20 flashcards.

    Formato:

    PERGUNTA:
    ...

    RESPOSTA:
    ...

    """

        response = client.chat.completions.create(

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            model="llama-3.3-70b-versatile"
        )

        return response.choices[0].message.content

def gerar_faq(contexto):

    prompt = f"""
Crie 10 perguntas e respostas
baseadas no conteúdo abaixo.

Formato:

Pergunta:
...

Resposta:
...

Conteúdo:

{contexto}
"""

    response = client.chat.completions.create(

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        model="llama-3.3-70b-versatile"
    )

    return response.choices[0].message.content

def gerar_material_estudo(contexto):

    prompt = f"""
Com base no conteúdo abaixo, gere um material de estudo completo.

Inclua:

1. Resumo simples
2. Resumo técnico
3. Principais tópicos
4. Glossário
5. 5 Flashcards
6. 5 Perguntas de revisão

Conteúdo:

{contexto}

Responda em português e organize por seções.
"""

    response = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        model="llama-3.3-70b-versatile"
    )

    return response.choices[0].message.content

def gerar_aula(contexto):

    prompt = f"""
Transforme o conteúdo abaixo
em uma aula escrita.

Estrutura:

1. Introdução

2. Explicação passo a passo

3. Exemplos

4. Resumo Final

Use linguagem didática.

Conteúdo:

{contexto}
"""

    response = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        model="llama-3.3-70b-versatile"
    )

    return response.choices[0].message.content

def gerar_plano_estudos(contexto):

    prompt = f"""
Com base no conteúdo:

{contexto}

Crie um plano de estudos.

Formato:

Dia 1:
...

Dia 2:
...

Dia 3:
...

Até concluir o tema.
"""

    response = client.chat.completions.create(

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        model="llama-3.3-70b-versatile"
    )

    return response.choices[0].message.content

