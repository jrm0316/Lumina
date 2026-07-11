from groq import Groq

client = Groq()

def gerar_post_linkedin(contexto):

    prompt = f"""
Com base no conteúdo abaixo, crie uma publicação para LinkedIn.

Estrutura:

- Título chamativo
- Introdução
- Principais aprendizados
- Conclusão
- Hashtags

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

def titulo_linkedin(contexto):

    prompt = f"""
Crie 10 títulos chamativos para LinkedIn
baseados neste conteúdo.

Regras:

- Profissionais
- Curtos
- Chamem atenção
- Relacionados ao conteúdo

Liste apenas os títulos.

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