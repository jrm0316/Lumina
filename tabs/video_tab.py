import streamlit.components.v1 as components
import streamlit as st

from timestamp_utils import formatar_timestamp
from busca import buscar_palavra

def render_video():

    if "textos" not in st.session_state:
        st.warning("Nenhum vídeo processado.")
        return

    st.subheader("🎥 Vídeo")

    video_path = st.session_state["video_path"]

    with open(video_path, "rb") as video_file:
        video_bytes = video_file.read()
        st.video(
            video_bytes,
            start_time=st.session_state.get(
                "video_start_time",
                0
            )
        )

    st.subheader("📂 Informações")

    st.info(
    f"""
Idioma: {st.session_state['idioma']}

Palavras: {st.session_state['quantidade_palavras']}

Trechos: {len(st.session_state['textos'])}
"""
    )

    if (
        "favoritos"
        in st.session_state
    ):

        st.subheader(
            "⭐ Favoritos"
        )

        for item in st.session_state[
            "favoritos"
        ]:

            st.info(
                formatar_timestamp(
                    item["inicio"]
                )
            )

            st.write(
                item["texto"]
            )
# ===================================
# BUSCA POR PALAVRA
# ===================================    
    st.divider()

    st.subheader(
        "🔍 Buscar Palavra"
    )

    palavra_busca = st.text_input(
        "Digite uma palavra"
    )

    if st.button(
        "🔍 Buscar",
        key="buscar_palavra"
    ):

        resultados = buscar_palavra(
            st.session_state["textos"],
            palavra_busca
        )

        st.success(
            f"{len(resultados)} ocorrência(s)"
        )

        for resultado in resultados:

            timestamp = int(
                resultado["inicio"]
            )

            if st.button(
                f"▶️ Ir para {formatar_timestamp(timestamp)}",
                key=f"jump_{timestamp}"
            ):

                st.session_state[
                    "video_start_time"
                ] = timestamp

                st.rerun()
                
            st.write(
                resultado["texto"]
            )
# =========================
# ESTATÍSTICAS
# =========================

    st.subheader(
        "📊 Estatísticas"
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "📄 Trechos",
            len(
                st.session_state[
                    "textos"
                ]
            )
        )

    with col2:

        st.metric(
            "📝 Palavras",
            st.session_state[
                "quantidade_palavras"
            ]
        )

    with col3:

        st.metric(
            "🌎 Idioma",
            st.session_state[
                "idioma"
            ]
        )

    with col4:

        st.metric(
            "🎥 Vídeo",
            "Processado"
        )

    if (
        "textos"
        in st.session_state
    ):

        ultimo_trecho = (
            st.session_state[
                "textos"
            ][-1]
        )

        duracao = int(
            ultimo_trecho[
                "inicio"
            ]
        )

        horas = duracao // 3600

        minutos = (
            duracao % 3600
        ) // 60

        segundos = (
            duracao % 60
        )

        st.metric(
            "⏱️ Duração",
            f"{horas:02}:"
            f"{minutos:02}:"
            f"{segundos:02}"
        )
