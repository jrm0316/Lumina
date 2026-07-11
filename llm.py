import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

#print("CHAVE:", os.getenv("GROQ_API_KEY"))

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def resumir_capitulo(
    titulo,
    conteudo
):
    pass

def responder(pergunta, contexto, historico):
    prompt = f"""
Você é um assistente que responde perguntas
APENAS com base no contexto fornecido.

Se a informação não estiver presente no contexto,
responda exatamente:

"Não encontrei essa informação no vídeo analisado."

Não utilize conhecimento próprio.

HISTÓRICO:
{historico}

CONTEXTO:
{contexto}

PERGUNTA:
{pergunta}
"""

    response = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile"
    )

    return response.choices[0].message.content

def resumir_video(contexto):

    prompt = f"""
Explique o vídeo abaixo de forma simples.

Pense que o leitor nunca estudou o assunto.

Use linguagem acessível.

Evite termos técnicos sempre que possível.

Conteúdo:

{contexto}

Crie:

- Assunto principal
- Pontos importantes
- Conclusão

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

def extrair_topicos(contexto):

    prompt = f"""
Com base no conteúdo abaixo:

{contexto}

Liste apenas os principais tópicos do vídeo.

Formato:

• tópico 1
• tópico 2
• tópico 3

Seja objetivo.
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

def gerar_linha_tempo_real(contexto):

    prompt = f"""
Analise a transcrição abaixo.

Crie uma linha do tempo dos principais assuntos.

Formato:

00:00 Assunto

05:30 Assunto

12:15 Assunto

20:40 Assunto

Utilize apenas os tópicos mais importantes.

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

def resumo_tecnico(contexto):

    prompt = f"""
Analise o conteúdo abaixo.

Crie um resumo técnico.

Inclua:

1. Conceitos principais
2. Tecnologias citadas
3. Métodos utilizados
4. Termos importantes
5. Conclusão técnica

Conteúdo:

{contexto}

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

def gerar_glossario(contexto):

    prompt = f"""
Analise o conteúdo abaixo.

Identifique os principais termos técnicos,
siglas, tecnologias e conceitos importantes.

Para cada termo, explique de forma simples.

Formato:

Termo:
Explicação

Termo:
Explicação

Conteúdo:

{contexto}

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

def localizar_assunto(assunto, contexto):

    prompt = f"""
O trecho abaixo foi encontrado em uma busca.

Identifique rapidamente
sobre o que está sendo explicado.

Assunto procurado:
{assunto}

Trecho:
{contexto}

Responda em até 3 linhas.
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

def perguntas_revisao(contexto):

    prompt = f"""
Com base no conteúdo abaixo:

{contexto}

Crie 10 perguntas de revisão.

As perguntas devem ajudar
uma pessoa a estudar o tema.

Não forneça respostas.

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

def traduzir_para_portugues(texto):

    prompt = f"""
Traduza para português brasileiro.

Mantenha:

- Termos técnicos
- Nomes próprios
- Estrutura do texto

Texto:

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

def gerar_linha_tempo_real(contexto):

    prompt = f"""
Analise a transcrição abaixo.

Os timestamps já estão presentes.

Crie uma linha do tempo dos
principais assuntos.

Formato:

00:00 Introdução

04:12 Conceitos Básicos

12:44 Exemplos

25:10 Conclusão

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

#def gerar_apostila(contexto):

def resumo_ultra_rapido(contexto):

    prompt = f"""
Resuma o conteúdo abaixo em no máximo 5 tópicos.

Seja extremamente direto.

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

def termos_dificeis(contexto):

    prompt = f"""
Analise o conteúdo.

Liste os termos técnicos
mais difíceis.

Para cada termo:

- Definição simples
- Exemplo

Conteúdo:

{contexto}
"""

def detectar_idioma(texto):

    prompt = f"""
Qual é o idioma predominante
do texto abaixo?

Responda apenas com:

Português
Inglês
Espanhol

Texto:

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

def modo_professor(contexto):

    prompt = f"""
Explique o conteúdo abaixo
como um professor experiente.

Inclua:

- Conceitos
- Exemplos
- Analogias
- Aplicações práticas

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

def professor_particular(contexto):

    prompt = f"""
Você é um professor particular experiente.

Seu objetivo é ensinar o conteúdo abaixo
para alguém que nunca estudou o assunto.

Explique:

1. O que é o tema
2. Por que ele é importante
3. Conceitos fundamentais
4. Exemplos práticos
5. Erros comuns
6. Resumo final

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

def revisao_rapida(contexto):

    prompt = f"""
Crie uma revisão rápida do conteúdo.

Estrutura:

1. O que preciso lembrar
2. Conceitos principais
3. O que costuma gerar dúvidas
4. Resumo de 1 minuto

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

def resumo_linkedin(contexto):

    prompt = f"""
Crie uma publicação para LinkedIn.

Regras:

- Linguagem profissional
- Fácil leitura
- Até 150 palavras
- Finalize com reflexão

Conteúdo:

{contexto}
"""

def versao_acessivel(contexto):

    prompt = f"""
Reescreva o conteúdo abaixo.

Regras:

- Frases curtas
- Linguagem simples
- Explique termos técnicos
- Organize em tópicos
- Facilite a leitura

Público:

Comunidade surda e iniciantes.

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

def modo_entrevista(contexto):

    prompt = f"""
Com base no conteúdo abaixo,
crie uma entrevista.

Formato:

Pergunta:
Resposta:

Crie 10 perguntas.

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

def resumo_executivo(contexto):

    prompt = f"""
Crie um resumo executivo.

Objetivo:

Permitir que um gestor
entenda rapidamente o conteúdo.

Máximo:
10 tópicos.

Conteúdo:

{contexto}
"""

def traduzir_texto(texto):

    prompt = f"""
Traduza para português.

Texto:

{texto}
"""

def traduzir_para_portugues(contexto):

    prompt = f"""
Traduza todo o conteúdo abaixo para português.

Mantenha:

- nomes próprios
- termos técnicos importantes
- estrutura do texto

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

def identificar_publico_alvo(contexto):

    prompt = f"""
Analise o conteúdo.

Identifique para quem ele é indicado.

Exemplos:

- Iniciantes
- Estudantes
- Profissionais
- Especialistas

Explique.
    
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

def analisar_dificuldade(contexto):

    prompt = f"""
Analise o conteúdo.

Classifique:

- Fácil
- Intermediário
- Avançado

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

def extrair_pontos_chave(contexto):

    prompt = f"""
Extraia os 10 pontos mais importantes.

Formato:

• ponto

• ponto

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

def gerar_capitulos_temporais(
    contexto
):

    prompt = f"""
Com base na transcrição abaixo.

Os tempos estão no início
de cada linha.

Crie capítulos.

Formato:

00:00 Introdução

05:23 Tema

10:45 Tema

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

def ranking_assuntos(contexto):

    prompt = f"""
Liste os 10 assuntos mais importantes.

Ordene por relevância.

Formato:

1. assunto

2. assunto

3. assunto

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

def analisar_complexidade(
    contexto
):

    prompt = f"""
Classifique o conteúdo:

- Básico
- Intermediário
- Avançado

Explique.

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

def avaliar_conteudo(contexto):

    prompt = f"""
Avalie este conteúdo.

Dê uma nota de 0 a 10.

Explique os motivos.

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

def traduzir_conteudo(
    contexto,
    idioma_destino
):

    prompt = f"""
Traduza o conteúdo abaixo para {idioma_destino}.

Mantenha o significado.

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

def gerar_mapa_mental(contexto):

    prompt = f"""
Analise o conteúdo abaixo.

Crie um mapa mental hierárquico.

Formato:

TÓPICO PRINCIPAL
├── Subtópico
├── Subtópico
│   ├── Detalhe
│   ├── Detalhe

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

def resumir_por_capitulos(capitulos):

    resposta = []

    for capitulo in capitulos:

        prompt = f"""

    Resuma este capítulo em no máximo 10 linhas.

    Título:
    {capitulo["titulo"]}

    Conteúdo:
    {capitulo["texto"]}
    """

        resumo = llm.invoke(prompt)

        resposta.append(
            f"## {capitulo['titulo']}\n\n{resumo}"
        )

    return "\n\n".join(resposta)

def resumo_inteligente(textos):

    contexto = ""

    for trecho in textos:

        minutos = int(trecho["inicio"] // 60)
        segundos = int(trecho["inicio"] % 60)

        contexto += (
            f"[{minutos:02}:{segundos:02}] "
            f"{trecho['texto']}\n"
        )

    prompt = f"""
Analise a transcrição abaixo.

Crie um resumo estruturado.

Para cada tópico importante:

- Mostre o timestamp
- Mostre um título curto
- Mostre uma explicação breve

Formato:

00:00 Introdução

Resumo...

03:15 O que é RAG

Resumo...

08:42 Embeddings

Resumo...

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

def gerar_perguntas_sugeridas(contexto):

    prompt = f"""
Analise a transcrição.

Gere 10 perguntas inteligentes que uma pessoa faria sobre esse conteúdo.

Regras:

- Apenas as perguntas
- Uma por linha
- Sem numeração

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

def resumir_capitulo(capitulo, contexto):

    prompt = f"""
Capítulo:

{capitulo}

Transcrição:

{contexto}

Explique apenas esse capítulo.

Crie:

- Resumo
- Conceitos principais
- Pontos importantes
- Conclusão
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

def gerar_quiz(textos):

    contexto = "\n".join([
        t["texto"]
        for t in textos
    ])

    prompt = f"""
Crie 10 perguntas de múltipla escolha
baseadas na transcrição.

Formato:

1. Pergunta

A)
B)
C)
D)

Resposta correta: X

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

def gerar_flashcards(textos):

    contexto = "\n".join([
        t["texto"]
        for t in textos[:100]
    ])

    prompt = f"""
Crie flashcards para estudo.

Formato:

Pergunta:
...

Resposta:
...

Crie 20 flashcards.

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

def gerar_glossario(textos):

    contexto = "\n".join([
        t["texto"]
        for t in textos[:100]
    ])

    prompt = f"""
Analise a transcrição.

Crie um glossário dos principais termos.

Formato:

Termo:
Definição:

Gere entre 10 e 20 termos.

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

def gerar_exercicios(textos):

    contexto = "\n".join([
        t["texto"]
        for t in textos[:100]
    ])

    prompt = f"""
Crie exercícios baseados na transcrição.

Regras:

- Gere 10 exercícios.
- Misture perguntas teóricas e práticas.
- Use português.
- Não forneça respostas.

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

def gerar_plano_estudo(textos):

    contexto = "\n".join([
        t["texto"]
        for t in textos[:100]
    ])

    prompt = f"""
Analise a transcrição.

Crie um plano de estudos.

Formato:

📅 Dia 1
- Tema
- Objetivos
- Exercícios

📅 Dia 2
- Tema
- Objetivos
- Exercícios

Continue até cobrir todo o conteúdo.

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

def gerar_proximos_estudos(textos):

    contexto = "\n".join([
        t["texto"]
        for t in textos[:100]
    ])

    prompt = f"""
Você é um mentor técnico.

Analise o conteúdo estudado.

Liste:

1. O que o aluno aprendeu.
2. Lacunas de conhecimento.
3. Próximos assuntos recomendados.
4. Uma trilha de evolução.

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

def gerar_principais_topicos(contexto):

    prompt = f"""
Analise o conteúdo abaixo.

Extraia os 10 principais tópicos discutidos.

Formato:

1. Tópico
2. Tópico
3. Tópico

Não explique.
Retorne apenas a lista.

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