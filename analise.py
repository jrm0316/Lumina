from groq import Groq
import os

#from wordcloud_generator import gerar_wordcloud
import matplotlib.pyplot as plt

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def analisar_sentimento(contexto):

    prompt = f"""
Analise o sentimento geral do conteúdo.

Classifique como:

- Positivo
- Negativo
- Neutro

Explique o motivo.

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

def nivel_dificuldade(contexto):

    prompt = f"""
Analise o conteúdo abaixo.

Classifique como:

- Iniciante
- Intermediário
- Avançado

Explique rapidamente o motivo.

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

