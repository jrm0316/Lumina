import streamlit as st

from llm import (
    resumo_inteligente,
    resumir_capitulo,
    gerar_mapa_mental,
    gerar_linha_tempo_real,
    gerar_quiz,
    gerar_flashcards,
    gerar_glossario,
    gerar_exercicios,
    gerar_plano_estudo,
    gerar_proximos_estudos,
    gerar_principais_topicos
)

from analise import (
    analisar_sentimento,
    nivel_dificuldade
)

from certificate_generator import (
    gerar_certificado
)

from historico_estudos import (
    carregar_estudos
)

from video import gerar_capitulos
from video import identificar_locutores

from dashboard import (
    palavras_mais_frequentes,
    top_20_palavras,
    gerar_wordcloud,
    tamanho_trechos
)

import matplotlib.pyplot as plt

def render_analise():
    st.header("📊 Central de Análises")

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "😊 Sentimento",
            key="sentimento_analise"
        ):

            contexto_completo = "\n".join([
                t["texto"]
                for t in st.session_state["textos"]
            ])

            with st.spinner(
                "😊 Analisando sentimento..."
            ):

                sentimento = analisar_sentimento(
                    contexto_completo
                )

            st.subheader(
                "😊 Sentimento"
            )

            st.write(
                sentimento
            )

        if st.button(
            "🧠 Mapa Mental",
            key="mapa_mental_analise"
        ):

            contexto_completo = "\n".join([
                t["texto"]
                for t in st.session_state["textos"]
            ])

            with st.spinner(
                "🧠 Gerando mapa mental..."
            ):

                mapa = gerar_mapa_mental(
                    contexto_completo
                )

            with st.expander(
                "🧠 Mapa Mental",
                expanded=True
            ):

                st.code(mapa)

                st.download_button(
                    "⬇️ Baixar Mapa Mental",
                    mapa,
                    "mapa_mental.txt"
                )
    
    with col2:

        if st.button(
            "👥 Locutores",
            key="locutores_analise"
        ):

            contexto_completo = "\n".join([
                t["texto"]
                for t in st.session_state["textos"]
            ])

            with st.spinner(
                "👥 Identificando locutores..."
            ):

                locutores = identificar_locutores(
                    contexto_completo
                )

            with st.expander(
                "👥 Locutores",
                expanded=True
            ):

                st.write(
                    locutores
                )

                st.download_button(
                    "⬇️ Baixar Locutores",
                    locutores,
                    "locutores.txt"
                )
    
    with col1:
        if st.button(
            "📑 Capítulos",
            key="capitulos_analise"
        ):

            with st.spinner(
                "📑 Gerando capítulos..."
            ):

                capitulos = gerar_capitulos(
                    st.session_state["textos"]
                )

            linhas = capitulos.split("\n")

            with st.expander(
                "📑 Capítulos",
                expanded=True
            ):

                for linha in linhas:

                    if ":" in linha:

                        if st.button(
                            f"▶ {linha}",
                            key=f"cap_{linha}"
                        ):

                            timestamp = linha.split()[0]

                            partes = timestamp.split(":")

                            segundos = (
                                int(partes[0]) * 60
                                + int(partes[1])
                            )

                            st.session_state[
                                "video_start_time"
                            ] = segundos

                            st.success(
                                f"Pulando para {timestamp}"
                            )
                if st.button(
                    "📚 Resumir Capítulos",
                    key="resumir_capitulos"
                ):

                    with st.spinner(
                        "Gerando resumo..."
                    ):

                        resumo = resumir_capitulo(
                            capitulos,
                            "\n".join([
                                t["texto"]
                                for t in st.session_state["textos"]
                            ])
                        )

                    st.subheader(
                        "📚 Resumo dos Capítulos"
                    )

                    st.write(resumo)

        if st.button(
            "📚 Resumo Inteligente",
            key="resumo_inteligente"
        ):

            with st.spinner(
                "📚 Gerando resumo..."
            ):

                resumo = resumo_inteligente(
                    st.session_state["textos"]
                )

            with st.expander(
                "📚 Resumo Inteligente",
                expanded=True
            ):

                st.write(resumo)

                st.download_button(
                    "⬇️ Baixar Resumo",
                    resumo,
                    "resumo_inteligente.txt"
                )

        if st.button(
            "📝 Gerar Quiz",
            key="quiz_video"
        ):

            with st.spinner(
                "📝 Gerando quiz..."
            ):

                quiz = gerar_quiz(
                    st.session_state["textos"]
                )

            with st.expander(
                "📝 Quiz",
                expanded=True
            ):

                st.write(quiz)

                st.download_button(
                    "⬇️ Baixar Quiz",
                    quiz,
                    "quiz.txt"
                )

        if st.button(
            "🎓 Flashcards",
            key="flashcards_analise"
        ):

            with st.spinner(
                "🎓 Gerando flashcards..."
            ):

                flashcards = gerar_flashcards(
                    st.session_state["textos"]
                )

            with st.expander(
                "🎓 Flashcards",
                expanded=True
            ):

                st.write(
                    flashcards
                )

                st.download_button(
                    "⬇️ Baixar Flashcards",
                    flashcards,
                    "flashcards.txt"
                )
        
        if st.button(
            "📖 Glossário",
            key="glossario_analise"
        ):

            with st.spinner(
                "📖 Gerando glossário..."
            ):

                glossario = gerar_glossario(
                    st.session_state["textos"]
                )

            with st.expander(
                "📖 Glossário",
                expanded=True
            ):

                st.write(
                    glossario
                )

                st.download_button(
                    "⬇️ Baixar Glossário",
                    glossario,
                    "glossario.txt"
                )

        if st.button(
            "🎯 Exercícios",
            key="exercicios_analise"
        ):

            with st.spinner(
                "🎯 Gerando exercícios..."
            ):

                exercicios = gerar_exercicios(
                    st.session_state["textos"]
                )

            with st.expander(
                "🎯 Exercícios",
                expanded=True
            ):

                st.write(
                    exercicios
                )

                st.download_button(
                    "⬇️ Baixar Exercícios",
                    exercicios,
                    "exercicios.txt"
                )

        if st.button(
            "🎓 Plano de Estudos",
            key="plano_estudo_analise"
        ):

            with st.spinner(
                "🎓 Gerando plano..."
            ):

                plano = gerar_plano_estudo(
                    st.session_state["textos"]
                )

            with st.expander(
                "🎓 Plano de Estudos",
                expanded=True
            ):

                st.write(plano)

                st.download_button(
                    "⬇️ Baixar Plano",
                    plano,
                    "plano_estudos.txt"
                )

        if st.button(
            "☁️ Nuvem de Palavras",
            key="wordcloud"
        ):

            wordcloud = gerar_wordcloud(
                st.session_state["textos"]
            )

            fig, ax = plt.subplots(
                figsize=(12, 6)
            )

            ax.imshow(
                wordcloud,
                interpolation="bilinear"
            )

            ax.axis("off")

            st.pyplot(fig)
        
        if st.button(
            "❓ Quiz Automático",
            key="quiz_automatico"
        ):

            with st.spinner(
                "Gerando quiz..."
            ):

                quiz = gerar_quiz(
                    st.session_state["textos"]
                )

            with st.expander(
                "❓ Quiz",
                expanded=True
            ):

                st.write(quiz)

                st.download_button(
                    "⬇️ Baixar Quiz",
                    quiz,
                    "quiz.txt"
                )

    with col2:

        if st.button(
            "📊 Nível de Dificuldade",
            key="dificuldade_analise"
        ):

            contexto_completo = "\n".join([
                t["texto"]
                for t in st.session_state["textos"]
            ])

            with st.spinner(
                "📊 Analisando..."
            ):

                nivel = nivel_dificuldade(
                    contexto_completo
                )

            st.subheader(
                "📊 Nível de Dificuldade"
            )

            st.write(
                nivel
            )

        if st.button(
            "🕒 Linha do Tempo",
            key="timeline_analise"
        ):

            contexto_completo = "\n".join([
                t["texto"]
                for t in st.session_state["textos"]
            ])

            with st.spinner(
                "🕒 Gerando timeline..."
            ):
        
                timeline = gerar_linha_tempo_real(
                    contexto_completo
                )

            with st.expander(
                "🕒 Linha do Tempo",
                expanded=True
            ):

                st.write(
                    timeline
                )

                st.download_button(
                    "⬇️ Baixar Timeline",
                    timeline,
                    "timeline.txt"
                )

        if st.button(
            "📝 Gerar Quiz",
            key="quiz_analise"
        ):

            with st.spinner(
                "📝 Gerando Quiz..."
            ):

                quiz = gerar_quiz(
                    st.session_state["textos"]
                )

            with st.expander(
                "📝 Quiz",
                expanded=True
            ):

                st.write(quiz)

                st.download_button(
                    "⬇️ Baixar Quiz",
                    quiz,
                    "quiz.txt"
                )

        st.divider()

        st.subheader("📈 Estatísticas")

        st.info(
            "As estatísticas aparecerão aqui."
        )
    st.divider()

    st.subheader("📈 Dashboard")
    
    if st.button(
        "📈 Dashboard",
        key="dashboard_analise"
    ):

            contexto_completo = "\n".join([
                t["texto"]
                for t in st.session_state["textos"]
            ])

            with st.spinner(
                "📌 Extraindo tópicos..."
            ):

                topicos = gerar_principais_topicos(
                    contexto_completo
                )

            st.subheader(
                "📌 Principais Tópicos"
            )

            st.write(topicos)

            total_trechos = len(
                st.session_state["textos"]
            )

            total_palavras = sum(
                len(t["texto"].split())
                for t in st.session_state["textos"]
            )

            media = round(
                total_palavras /
                total_trechos,
                2
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "📄 Trechos",
                    total_trechos
                )

            with col2:
                st.metric(
                    "📝 Palavras",
                    total_palavras
                )

            with col3:
                st.metric(
                    "📊 Média",
                    media
                )

    # ==========================
    # CERTIFICADO
    # ==========================
    st.divider()

    st.subheader(
        "🎓 Certificado"
    )

    nome_aluno = st.text_input(
        "Seu nome"
    )

    if st.button(
        "🎓 Gerar Certificado"
    ):

        arquivo = gerar_certificado(
            nome_aluno,
            "Vídeo Estudado"
        )

        with open(
            arquivo,
            "rb"
        ) as f:

            st.download_button(
                "⬇️ Baixar Certificado",
                f,
                "certificado.pdf"
            )
    
    st.divider()

    st.subheader(
        "📚 Histórico de Estudos"
    )

    historico = carregar_estudos()

    for item in reversed(historico):

        st.write(
            f"📖 {item}"
        )
    
    st.divider()

    st.subheader(
        "🎓 Professor IA"
    )

    if st.button(
        "🎓 Gerar Material Completo"
    ):

        with st.spinner(
            "Professor IA trabalhando..."
        ):

            resumo = resumo_inteligente(
                st.session_state["textos"]
            )

            quiz = gerar_quiz(
                st.session_state["textos"]
            )

            flashcards = gerar_flashcards(
                st.session_state["textos"]
            )

            glossario = gerar_glossario(
                st.session_state["textos"]
            )

            plano = gerar_plano_estudo(
                st.session_state["textos"]
            )

        st.session_state[
            "material_professor"
        ] = {
            "resumo": resumo,
            "quiz": quiz,
            "flashcards": flashcards,
            "glossario": glossario,
            "plano": plano
        }

    if "material_professor" in st.session_state:

        material = st.session_state[
            "material_professor"
        ]

        with st.expander(
            "📚 Resumo",
            expanded=False
        ):
            st.write(material["resumo"])

        with st.expander(
            "❓ Quiz",
            expanded=False
        ):
            st.write(material["quiz"])

        with st.expander(
            "🧠 Flashcards",
            expanded=False
        ):
            st.write(material["flashcards"])

        with st.expander(
            "📖 Glossário",
            expanded=False
        ):
            st.write(material["glossario"])

        with st.expander(
            "🗓️ Plano de Estudos",
            expanded=False
        ):
            st.write(material["plano"])
        
        st.divider()

        st.subheader(
            "🎯 Mentor IA"
        )

        if st.button(
            "🎯 Gerar Trilha de Evolução"
        ):

            with st.spinner(
                "Analisando evolução..."
            ):

                trilha = gerar_proximos_estudos(
                    st.session_state["textos"]
                )

            st.write(
                trilha
            )