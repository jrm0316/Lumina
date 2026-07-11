import streamlit as st

import os

from rag import buscar
from llm import responder
from llm import gerar_perguntas_sugeridas

from cache_respostas import (
    buscar_resposta_cache,
    salvar_resposta
)

from timestamp_utils import formatar_timestamp
from favoritos import salvar_favorito

def render_chat():
    st.header("💬 Chat com o Vídeo")
    if "perguntas_sugeridas" not in st.session_state:

        contexto = "\n".join([
            t["texto"]
            for t in st.session_state["textos"]
        ])

        with st.spinner(
            "💡 Gerando perguntas..."
        ):

            perguntas = gerar_perguntas_sugeridas(
                contexto
            )

        st.session_state[
            "perguntas_sugeridas"
        ] = [
            p.strip()
            for p in perguntas.split("\n")
            if p.strip()
        ]

    st.subheader(
        "💡 Perguntas sugeridas"
    )

    for pergunta_sugerida in st.session_state[
    "perguntas_sugeridas"
]:

        if st.button(
            pergunta_sugerida,
            key=f"sug_{pergunta_sugerida}"
        ):

            with st.spinner(
                "🧠 Pensando..."
            ):

                resultado = buscar(
                    pergunta_sugerida,
                    st.session_state["textos"],
                    st.session_state["index"]
                )

                contexto = "\n".join([
                    r["texto"]
                    for r in resultado
                ])

                resposta = responder(
                    pergunta_sugerida,
                    contexto,
                    st.session_state["historico_chat"]
                )

            st.subheader(
                "🤖 Resposta"
            )

            st.write(
                resposta
            )

            st.session_state[
                "historico_chat"
            ].append(
                {
                    "pergunta": pergunta_sugerida,
                    "resposta": resposta
                }
            )
    
# =========================
# BUSCAR ASSUNTO
# =========================

    st.subheader("🔎 Buscar Assunto")

    st.info(
        """
    Exemplos:

    • Onde ele fala sobre Python?
    • Onde explica embeddings?
    • Onde fala sobre RAG?
    • Onde menciona FAISS?
    """
    )

    assunto = st.text_input(
        "Digite um assunto para localizar no vídeo",
        key="busca_assunto"
    )

    if assunto:

        resultados = buscar(
            assunto,
            st.session_state["textos"],
            st.session_state["index"]
        )
        st.subheader(
            "📍 Trechos Encontrados"
        )

        for r in resultados[:5]:
            if st.button(
                f"⭐ Salvar {r['inicio']}",
                key=f"fav_{r['inicio']}"
            ):

                if (
                    "favoritos"
                    not in st.session_state
                ):
                    st.session_state[
                        "favoritos"
                    ] = []

                st.session_state["favoritos"].append(r)
                salvar_favorito(r)

            st.info(
                f"{formatar_timestamp(r['inicio'])}"
            )

            st.write(
                r["texto"]
            )

        if resultados:

            st.subheader(
                "🔎 Resultados Encontrados"
            )

            for i, resultado in enumerate(
                resultados[:5],
                start=1
            ):

                timestamp = int(
                    resultado["inicio"]
                )

                minutos = timestamp // 60
                segundos = timestamp % 60

                with st.expander(
                    f"Resultado {i} - "
                    f"{minutos:02}:{segundos:02}"
                ):

                    st.write(
                        resultado["texto"]
                    )

                st.divider()

    if "perguntas_sugeridas" not in st.session_state:

        contexto = "\n".join([
            t["texto"]
            for t in st.session_state["textos"]
        ])

        with st.spinner(
            "💡 Gerando perguntas..."
        ):

            perguntas = gerar_perguntas_sugeridas(
                contexto
            )

        st.session_state[
            "perguntas_sugeridas"
        ] = perguntas.split("\n")