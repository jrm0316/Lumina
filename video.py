import os

from groq import Groq

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def gerar_capitulos(textos):

    contexto = ""

    for trecho in textos:

        minutos = int(trecho["inicio"] // 60)
        segundos = int(trecho["inicio"] % 60)

        contexto += (
            f"[{minutos:02}:{segundos:02}] "
            f"{trecho['texto']}\n"
        )

    prompt = f"""
Analise a transcrição.

Divida o conteúdo em capítulos.

Formato:

00:00 Introdução
03:15 Conceitos Básicos
08:42 Exemplos Práticos

Transcrição:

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

def identificar_locutores(contexto):

    prompt = f"""
Analise a transcrição abaixo.

Identifique possíveis mudanças de locutor.

Formato:

[Locutor 1]
fala

[Locutor 2]
fala

Transcrição:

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

def explicar_video(contexto):

    prompt = f"""
Explique este vídeo para uma pessoa iniciante.

Estrutura:

1. Sobre o que é o vídeo
2. Principais ideias
3. O que é importante entender
4. Conclusão

Use linguagem simples.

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

def corrigir_transcricao(texto):

    prompt = f"""
Corrija a transcrição abaixo.

Regras:

- Corrija nomes próprios.
- Corrija termos técnicos.
- Corrija siglas.
- Não resuma.
- Não remova conteúdo.
- Preserve o significado original.

Transcrição:

{texto}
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