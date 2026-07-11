from tabs.chat_tab import render_chat
from tabs.estudo_tab import render_estudo
from tabs.analise_tab import render_analise
from tabs.linkedin_tab import render_linkedin
from tabs.video_tab import render_video

import streamlit as st
import os

import streamlit.components.v1 as components
from youtube_loader import baixar_audio_youtube
from audio_loader import carregar_audio

from rag import (
    gerar_embeddings,
    criar_indice,
    buscar,
    salvar_cache,
    carregar_cache
)

from llm import (
    responder,
    resumir_video,
    extrair_topicos,
    gerar_linha_tempo_real,
    resumo_tecnico,
    gerar_glossario,
    perguntas_revisao,
    detectar_idioma,
    modo_professor,
    professor_particular,
    revisao_rapida,
    versao_acessivel,
    modo_entrevista,
    traduzir_para_portugues,
    identificar_publico_alvo,
    analisar_dificuldade,
    gerar_mapa_mental,
    gerar_capitulos_temporais,
    ranking_assuntos,
    analisar_complexidade,
    extrair_pontos_chave,
    avaliar_conteudo,
    traduzir_conteudo
    )

from estudo import (
    gerar_quiz,
    gerar_flashcards,
    gerar_faq,
    gerar_material_estudo,
    gerar_aula,
    gerar_plano_estudos
)

from memory import adicionar_interacao, obter_historico
from resumo import GeradorResumo

from pdf_generator import gerar_pdf

from historico_videos import (
    salvar_video,
    carregar_historico
)

from capitulos import (
    gerar_contexto_temporal
)

from tts import (
    gerar_audio,
    gerar_audio_resposta,
    mostrar_audio
)

from dashboard import (
    palavras_mais_frequentes,
    top_20_palavras,
    gerar_wordcloud,
    tamanho_trechos
)

from timestamp_utils import (
    formatar_timestamp
)

from linkedin import ( 
 gerar_post_linkedin,
 titulo_linkedin
)

from video import (
    explicar_video,
    corrigir_transcricao,
    identificar_locutores,
    gerar_capitulos
)

from analise import(
    analisar_sentimento,
    nivel_dificuldade
)

from busca import buscar_palavra
from anki_export import gerar_anki

from projetos import (
    salvar_projeto,
    carregar_projetos
)

from favoritos import (
    salvar_favorito,
    carregar_favoritos
)

from utils import gerar_id_video

from cache_respostas import (
    buscar_resposta_cache,
    salvar_resposta
)

from bm25_search import criar_bm25

from historico_estudos import (
    salvar_estudo
)

# =========================
# CONFIG
# =========================

st.set_page_config(page_title="Chat com Vídeos")

st.title("Chat com Vídeos usando RAG")

# =========================
# SESSION STATE
# =========================
if "historico_chat" not in st.session_state:
    st.session_state["historico_chat"] = []

if "historico_estudos" not in st.session_state:
    st.session_state["historico_estudos"] = []

if "favoritos" not in st.session_state:
    st.session_state["favoritos"] = carregar_favoritos()

if "quiz" not in st.session_state:
    st.session_state["quiz"] = ""

if "flashcards" not in st.session_state:
    st.session_state["flashcards"] = ""

if "faq" not in st.session_state:
    st.session_state["faq"] = ""

if "aula" not in st.session_state:
    st.session_state["aula"] = ""

if "material" not in st.session_state:
    st.session_state["material"] = ""

if "plano" not in st.session_state:
    st.session_state["plano"] = ""

# =========================
# UPLOAD
# =========================
youtube_url = st.text_input(
    "Ou cole uma URL do YouTube"
)

uploaded_file = st.file_uploader(
    "Envie um vídeo ou áudio",
    type=["mp4", "mp3", "wav"]
)

# =========================
# PROCESSAMENTO
# =========================

if uploaded_file or youtube_url:

    os.makedirs("temp", exist_ok=True)

    # =========================
    # YOUTUBE
    # =========================

    if youtube_url:

        st.info("📥 Baixando áudio do YouTube...")

        caminho_arquivo = baixar_audio_youtube(
            youtube_url
        )
        st.session_state["video_path"] = caminho_arquivo # SALVA AQUI
        st.success("Áudio baixado!")

    # =========================
    # UPLOAD
    # =========================

    else:

        caminho_arquivo = f"temp/{uploaded_file.name}" #SALVA AQUI

        with open(caminho_arquivo, "wb") as f:

            f.write(uploaded_file.read())

        st.success("Arquivo enviado!")
        st.session_state["video_path"] = caminho_arquivo #SALVA AQUI

    st.success("Arquivo enviado com sucesso!")

    if st.button("⚙️ Processar"):

        progresso = st.progress(0)

        with st.spinner("🎤 Transcrevendo áudio..."):

            textos = carregar_audio(
                caminho_arquivo
            )

        progresso.progress(25)

        textos_str = [
            t["texto"]
            for t in textos
        ]

        contexto_completo = "\n".join(
            textos_str
        )

        quantidade_palavras = len(
            contexto_completo.split()
        )

        st.session_state[
            "quantidade_palavras"
        ] = quantidade_palavras

        idioma = detectar_idioma(
            contexto_completo[:5000]
        )

        st.session_state[
            "idioma"
        ] = idioma

        progresso.progress(50)

        video_id = os.path.splitext(
            os.path.basename(caminho_arquivo)
        )[0]

        index, embeddings, textos_cache = carregar_cache(
            video_id
        )

        if index is not None:

            st.success("📦 Cache carregado!")

            st.session_state["index"] = index
            st.session_state["textos"] = textos_cache

        else:

            textos_str = [
                t["texto"]
                for t in textos
            ]

            embeddings = gerar_embeddings(
                textos_str
            )

            index = criar_indice(
                embeddings
            )

            salvar_cache(
                index,
                embeddings,
                textos,
                video_id
            )

            st.session_state["index"] = index
            st.session_state["textos"] = textos

            bm25 = criar_bm25(
                st.session_state["textos"]
            )

            st.session_state["bm25"] = bm25

            st.success(
                "📦 Novo cache criado!"
            )

        progresso.progress(100)

        st.session_state[
            "index"
        ] = index

        ultimo_trecho = st.session_state["textos"][-1]

        duracao = int(
            ultimo_trecho["inicio"]
        )

        salvar_video(
            os.path.basename(
                caminho_arquivo
            ),
            idioma,
            quantidade_palavras,
            duracao
        )

        st.success(
            "✅ Vídeo processado!"
        )
        salvar_estudo(
            os.path.basename(
                caminho_arquivo
            )
        )

        salvar_projeto(
            os.path.basename(
                caminho_arquivo
            )
        )

        st.success(
            f"🌎 Idioma detectado: {idioma}"
        )

        total_trechos = len(
            st.session_state[
                "textos"
            ]
        )

        total_palavras = sum(
            len(t["texto"].split())
            for t in st.session_state[
                "textos"
            ]
        )

        tempo_leitura = round(
            total_palavras / 200
        )

        col1, col2, col3 = st.columns(3)
        with col3:

            st.metric(
                "📚 Leitura",
                f"{tempo_leitura} min"
            )

        col1, col2 = st.columns(2)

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

# =========================
# CHAT
# =========================

video_bytes = None

#st.write(list(st.session_state.keys()))
#for chave in st.session_state.keys():
#    st.write(chave)

if "index" in st.session_state:
    st.sidebar.title("🎥 VideoGPT")

    st.sidebar.success(
        "✅ Vídeo Processado"
    )

    st.sidebar.metric(
        "🌎 Idioma",
        st.session_state["idioma"]
    )

    st.sidebar.metric(
        "📝 Palavras",
        st.session_state["quantidade_palavras"]
    )

    st.sidebar.metric(
        "📄 Trechos",
        len(
            st.session_state["textos"]
        )
    )
    st.sidebar.divider()

    st.sidebar.subheader(
        "📂 Projetos"
    )

    projetos = carregar_projetos()

    for projeto in projetos[-10:]:

        st.sidebar.write(
            f"📁 {projeto}"
        )

    ultimo_trecho = (
        st.session_state["textos"][-1]
    )

    duracao = int(
        ultimo_trecho["inicio"]
    )

    horas = duracao // 3600

    minutos = (
        duracao % 3600
    ) // 60

    segundos = (
        duracao % 60
    )

    st.sidebar.metric(
        "⏱️ Duração",
        f"{horas:02}:{minutos:02}:{segundos:02}"
    )

    tab_chat, tab_estudo, tab_analise, tab_linkedin, tab_video = st.tabs([
        "💬 Chat",
        "📚 Estudo",
        "📊 Análise",
        "💼 LinkedIn",
        "🎥 Vídeo"
    ])

    with tab_chat:
        render_chat()
        
    with tab_estudo:
        render_estudo()

    with tab_analise:
        render_analise()                

    with tab_linkedin:
        render_linkedin()                

    with tab_video:
        render_video()
       