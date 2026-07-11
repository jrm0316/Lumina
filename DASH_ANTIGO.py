# =========================
# DASHBOARD
# =========================

if st.button(
    "📈 Dashboard"
):

    df = palavras_mais_frequentes(
        st.session_state[
            "textos"
        ]
    )

    st.subheader(
        "📈 Palavras Mais Frequentes"
    )

    st.bar_chart(
        df.set_index(
            "Palavra"
        )
    )

# =========================
# WORD CLOUD
# =========================

if st.button(
    "☁️ Nuvem de Palavras"
):

    wc = gerar_wordcloud(
        st.session_state[
            "textos"
        ]
    )

    st.image(
        wc.to_array()
    )

# =========================
# ESTATÍSTICAS AVANÇADAS
# =========================

if st.button(
    "📊 Estatísticas Avançadas"
):

    total_trechos = len(
        st.session_state[
            "textos"
        ]
    )

    total_palavras = sum(
        len(
            t["texto"].split()
        )
        for t in st.session_state[
            "textos"
        ]
    )

    media = round(
        total_palavras /
        total_trechos,
        2
    )

    st.metric(
        "📄 Trechos",
        total_trechos
    )

    st.metric(
        "📝 Palavras",
        total_palavras
    )

    st.metric(
        "📊 Média/Trecho",
        media
    )

# =========================
# AVALIAÇÃO
# =========================

if st.button(
    "⭐ Avaliar Conteúdo"
):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    avaliacao = avaliar_conteudo(
        contexto_completo
    )

    st.subheader(
        "⭐ Avaliação"
    )

    st.write(
        avaliacao
    )

# =========================
# QUIZ
# =========================

if st.button("📝 Quiz"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    with st.spinner(
        "📝 Gerando quiz..."
    ):

        quiz = gerar_quiz(
            contexto_completo
        )
        st.download_button(
            label="⬇️ Baixar Quiz",
            data=quiz,
            file_name="quiz.txt",
            mime="text/plain"
        )

    st.subheader(
        "📝 Quiz"
    )

    st.write(
        quiz
    )

# =========================
# PLAYER DE VÍDEO
# =========================

if (
    "index" in st.session_state
    and "video_path" in st.session_state
):

    import base64

    video_path = st.session_state[
        "video_path"
    ]

    with open(
        video_path,
        "rb"
    ) as video_file:

        video_bytes = video_file.read()

    video_base64 = (
        base64.b64encode(
            video_bytes
        ).decode()
    )

    file_extension = (
        video_path.split(".")[-1]
    )

    media_type = {
        "mp4": "video/mp4",
        "mp3": "audio/mpeg",
        "wav": "audio/wav"
    }.get(
        file_extension,
        "video/mp4"
    )

    video_html = f"""
    <video
        id="video-player"
        width="100%"
        height="500"
        controls
    >
        <source
            src="data:{media_type};base64,{video_base64}"
            type="{media_type}"
        >
    </video>
    """

    components.html(
        video_html,
        height=520
    )

else:

    st.info(
        "📂 Nenhum vídeo carregado."
    )

    # =========================
    # HISTÓRICO
    # =========================

    st.subheader(
        "📜 Histórico"
    )

    historico = carregar_historico()

    for video in historico:

        st.write(
            f"🎥 {video}"
        )
    st.subheader("📄 Análise do Vídeo")

# =========================
# MATERIAL DE ESTUDO
# =========================

    if st.button("🎓 Gerar Material de Estudo"):

        contexto_completo = "\n".join([
            t["texto"]
            for t in st.session_state["textos"]
        ])

        with st.spinner("🧠 Gerando material de estudo..."):

            material = gerar_material_estudo(
                contexto_completo
            )
            st.download_button(
                label="⬇️ Baixar Material",
                data=material,
                file_name="material_estudo.txt",
                mime="text/plain"
            )

        st.subheader("🎓 Material de Estudo")

        st.write(material)

        audio_material = gerar_audio_resposta(
            material[:4000]
        )

        audio_file = open(
            audio_material,
            "rb"
        )

        st.audio(
            audio_file.read(),
            format="audio/mp3"
        )

        st.success(
            "✅ Material gerado com sucesso!"
        )
        st.info(
            f"📄 Tamanho: {len(material.split())} palavras"
        )
        caminho_pdf = gerar_pdf(
            material
        )

        with open(
            caminho_pdf,
            "rb"
        ) as f:

            st.download_button(
                "📄 Baixar PDF",
                f,
                file_name="material_estudo.pdf"
            )
        caminho_docx = gerar_docx(
            material
        )

        with open(
            caminho_docx,
            "rb"
        ) as f:

            st.download_button(
                "📝 Baixar DOCX",
                f,
                file_name="material_estudo.docx"
            )

        st.download_button(
            "📥 Baixar Material",
            material,
            file_name="material_estudo.txt",
            mime="text/plain"
        )

    if st.button("🎓 Gerar Aula"):

        contexto_completo = "\n".join([
            t["texto"]
            for t in st.session_state["textos"]
        ])

        aula = gerar_aula(
            contexto_completo
        )
        st.download_button(
            label="⬇️ Baixar Aula",
            data=aula,
            file_name="aula.txt",
            mime="text/plain"
        )

        st.subheader(
            "🎓 Aula Gerada"
        )

        st.write(aula)
    
# =========================
# PDF
# =========================

if st.button("📄 Gerar PDF"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    arquivo_pdf = gerar_pdf(
        contexto_completo
    )

    with open(
        arquivo_pdf,
        "rb"
    ) as file:

        st.download_button(
            "📥 Baixar PDF",
            file,
            file_name="material_estudo.pdf",
            mime="application/pdf"
        )
    
    # =========================
    # RESUMO SIMPLES
    # =========================

    if st.button("📄 Resumo Simples"):

        contexto_completo = "\n".join([
            t["texto"]
            for t in st.session_state["textos"]
        ])

        with st.spinner("🧠 Gerando resumo..."):

            resumo = resumir_video(contexto_completo)

        st.subheader("📄 Resumo do Vídeo")

        st.write(resumo)
        audio_resumo = gerar_audio_resposta(
            resumo
        )

        audio_file = open(
            audio_resumo,
            "rb"
        )

        st.audio(
            audio_file.read(),
            format="audio/mp3"
        )
        with open(
            audio_material,
            "rb"
        ) as f:

            st.download_button(
                "🎙️ Baixar Áudio",
                f,
                file_name="resumo.mp3"
            )

            st.subheader("📚 Tópicos Principais")

# =========================
# RESUMO TÉCNICO
# =========================

if st.button("📘 Resumo Técnico"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    with st.spinner("🧠 Gerando resumo técnico..."):

        resumo = resumo_tecnico(
            contexto_completo
        )

    st.subheader("📘 Resumo Técnico")

    st.write(resumo)

# =========================
# FLASHCARDS
# =========================

if st.button("📝 Flashcards"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    with st.spinner("🧠 Gerando flashcards..."):

        flashcards = gerar_flashcards(
            contexto_completo
        )
        st.download_button(
            label="⬇️ Baixar Flashcards",
            data=flashcards,
            file_name="flashcards.txt",
            mime="text/plain"
        )

    st.subheader("📝 Flashcards")

    st.write(flashcards)

# =========================
# GLOSSÁRIO
# =========================

if st.button("📖 Glossário"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    with st.spinner("🧠 Gerando glossário..."):

        glossario = gerar_glossario(
            contexto_completo
        )

    st.subheader("📖 Glossário")

    st.write(glossario)

    audio_glossario = gerar_audio(
        glossario
    )

    with open(
        audio_glossario,
        "rb"
    ) as f:

        st.audio(
            f.read(),
            format="audio/mp3"
        )

    with open(
        audio_glossario,
        "rb"
    ) as f:

        st.download_button(
            "🎙️ Baixar Áudio",
            f,
            file_name="glossario.mp3"
        )

# =========================
# MODO PROFESSOR
# =========================

if st.button(
    "👨‍🏫 Modo Professor"
):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    aula = modo_professor(
        contexto_completo
    )

    st.write(aula)

# =========================
# PROFESSOR PARTICULAR
# =========================

if st.button("👨‍🏫 Professor Particular"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    with st.spinner(
        "👨‍🏫 Preparando explicação..."
    ):

        explicacao = professor_particular(
            contexto_completo
        )

    st.subheader(
        "👨‍🏫 Professor Particular"
    )

    st.write(explicacao)

# =========================
# POST PARA LINKEDIN
# =========================

if st.button("📖 Post para LinkedIn"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    with st.spinner("🧠 Gerando..."):

        post = gerar_post_linkedin(
            contexto_completo
        )

    st.subheader("📖 Post para LinkedIn")

    st.write(post)

# =========================
# REVISÃO RÁPIDA
# =========================

if st.button("⚡ Revisão Rápida"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    revisao = revisao_rapida(
        contexto_completo
    )

    st.subheader(
        "⚡ Revisão Rápida"
    )

    st.write(revisao)

# =========================
# TÍTULOS PARA LINKEDIN
# =========================

if st.button("🏷️ Títulos para LinkedIn"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    titulos = titulo_linkedin(
        contexto_completo
    )

    st.subheader(
        "🏷️ Sugestões de Títulos"
    )

    st.write(titulos)

# =========================
# FAQ
# =========================

if st.button("❓ FAQ do Vídeo"):

    contexto_completo = "\n".join([

        t["texto"]

        for t in st.session_state["textos"]
    ])

    with st.spinner(
        "❓ Gerando FAQ..."
    ):

        faq = gerar_faq(
            contexto_completo
        )
        st.download_button(
            label="⬇️ Baixar FAQ",
            data=faq,
            file_name="faq.txt",
            mime="text/plain"
        )

    st.subheader(
        "❓ FAQ do Vídeo"
    )

    st.write(faq)
    mostrar_audio(
        faq,
        "faq"
    )

# =========================
# IDENTIFICAR LOCUTORES
# =========================

if st.button("👥 Identificar Locutores"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    with st.spinner(
        "🧠 Identificando locutores..."
    ):

        locutores = identificar_locutores(
            contexto_completo
        )

    st.subheader(
        "👥 Locutores"
    )

    st.write(locutores)

# =========================
# PÚBLICO-ALVO
# =========================

if st.button("🎯 Público-Alvo"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    with st.spinner(
        "🧠 Identificando público..."
    ):

        publico = identificar_publico_alvo(
            contexto_completo
        )

    st.subheader(
        "🎯 Público-Alvo"
    )

    st.write(
        publico
    )

# =========================
# CAPÍTULOS
# =========================

if st.button("📖 Capítulos"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    with st.spinner(
        "🧠 Gerando capítulos..."
    ):

        capitulos = gerar_capitulos(
            contexto_completo
        )

    st.subheader(
        "📖 Capítulos"
    )

    st.write(
        capitulos
    )

# =========================
# MAPA MENTAL
# =========================

if st.button("🧠 Mapa Mental", key="mapa_mental_2"):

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

    st.subheader(
        "🧠 Mapa Mental"
    )

    st.code(
        mapa
    )

# =========================
# PLANO DE ESTUDOS
# =========================

if st.button("📅 Plano de Estudos"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    plano = gerar_plano_estudos(
        contexto_completo
    )

    st.subheader(
        "📅 Plano de Estudos"
    )

    st.write(
        plano
    )

# =========================
# PONTOS-CHAVE
# =========================

if st.button("⭐ Pontos-Chave"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    pontos = extrair_pontos_chave(
        contexto_completo
    )

    st.subheader(
        "⭐ Pontos-Chave"
    )

    st.write(
        pontos
    )

# =========================
# CAPÍTULOS TEMPORAIS
# =========================

if st.button(
    "🎬 Capítulos Reais"
):

    contexto_temporal = (
        gerar_contexto_temporal(
            st.session_state[
                "textos"
            ]
        )
    )

    capitulos = (
        gerar_capitulos_temporais(
            contexto_temporal
        )
    )

    st.subheader(
        "🎬 Capítulos"
    )

    st.write(
        capitulos
    )

# =========================
# RANKING DE ASSUNTOS
# =========================

if st.button(
    "🏆 Ranking de Assuntos"
):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    ranking = ranking_assuntos(
        contexto_completo
    )

    st.subheader(
        "🏆 Ranking"
    )

    st.write(
        ranking
    )

# =========================
# COMPLEXIDADE
# =========================

if st.button(
    "🧠 Complexidade"
):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state[
            "textos"
        ]
    ])

    with st.spinner(
        "🧠 Analisando complexidade..."
    ):

        resultado = analisar_complexidade(
            contexto_completo
        )

    st.subheader(
        "🧠 Complexidade"
    )

    st.write(
        resultado
    )

# =========================
# TRADUÇÃO
# =========================

idioma_destino = st.selectbox(

    "🌎 Traduzir para",

    [
        "Inglês",
        "Espanhol",
        "Francês",
        "Alemão"
    ]
)

if st.button(
    "🌎 Traduzir Conteúdo"
):

    contexto_completo = "\n".join([

        t["texto"]

        for t in st.session_state[
            "textos"
        ]
    ])

    with st.spinner(
        "🌎 Traduzindo..."
    ):

        traducao = traduzir_conteudo(
            contexto_completo,
            idioma_destino
        )

    st.subheader(
        f"🌎 Tradução - {idioma_destino}"
    )

    st.write(
        traducao
    )

# =========================
# DASHBOARD AVANÇADO
# =========================

if st.button(
    "📈 Dashboard Avançado"
):

    df = top_20_palavras(
        st.session_state[
            "textos"
        ]
    )

    st.subheader(
        "📈 Top 20 Palavras"
    )

    st.bar_chart(
        df.set_index(
            "Palavra"
        )
    )

    # =========================
    # DISTRIBUIÇÃO DOS TRECHOS
    # =========================

    df_trechos = tamanho_trechos(
        st.session_state[
            "textos"
        ]
    )

    st.subheader(
        "📊 Distribuição dos Trechos"
    )

    st.bar_chart(
        df_trechos
    )

    st.subheader(
        "📊 Estatísticas"
    )

    if "textos" in st.session_state:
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

# =========================
# CAPÍTULOS INTELIGENTES
# =========================

if st.button(
    "🎬 Capítulos Inteligentes"
):

    contexto_completo = "\n".join([

        t["texto"]

        for t in st.session_state[
            "textos"
        ]
    ])

    with st.spinner(
        "🎬 Gerando capítulos..."
    ):

        capitulos = gerar_capitulos(
            contexto_completo
        )

    st.subheader(
        "🎬 Capítulos"
    )

    st.write(
        capitulos
    )
    st.download_button(
        "📥 Baixar Capítulos",
        capitulos,
        file_name="capitulos.txt",
        mime="text/plain"
    )
# =========================
# SENTIMENTO
# =========================

if st.button("😊 Analisar Sentimento", key="sentimento_1"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    with st.spinner(
        "🧠 Analisando sentimento..."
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

# =========================
# NÍVEL DE DIFICULDADE
# =========================

if st.button(
    "📊 Nível de Dificuldade",
    key="nivel_dificuldade_1"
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

    st.write(nivel)

# =========================
# VERSÃO ACESSÍVEL
# =========================

if st.button(
    "🧏 Versão Acessível"
):

    contexto_completo = "\n".join([

        t["texto"]

        for t in st.session_state["textos"]
    ])

    with st.spinner(
        "🧏 Adaptando conteúdo..."
    ):

        acessivel = versao_acessivel(
            contexto_completo
        )

    st.subheader(
        "🧏 Versão Acessível"
    )

    st.write(acessivel)

# =========================
# LINHA DO TEMPO REAL
# =========================
if st.button(
    "🎤 Modo Entrevista"
):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    entrevista = modo_entrevista(
        contexto_completo
    )

    st.subheader(
        "🎤 Entrevista"
    )

    st.write(
        entrevista
    )

# =========================
# LINHA DO TEMPO REAL
# =========================

if st.button(
    "🕒 Linha do Tempo",
    key="timeline_analise"
):

    contexto_temporal = "\n".join([

        f"{int(t['inicio']//60):02}:"
        f"{int(t['inicio']%60):02} "
        f"{t['texto']}"

        for t in st.session_state["textos"]
    ])

    with st.spinner(
        "🕒 Gerando linha do tempo..."
    ):

        timeline = gerar_linha_tempo_real(
            contexto_temporal
        )

    st.subheader(
        "🕒 Linha do Tempo"
    )

    st.write(
        timeline
    )

# =========================
# CORRIGIR TRANSCRIÇÃO
# =========================

if st.button("🛠 Corrigir Transcrição"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    with st.spinner(
        "🧠 Corrigindo transcrição..."
    ):

        corrigida = corrigir_transcricao(
            contexto_completo
        )

    st.subheader(
        "🛠 Transcrição Corrigida"
    )

    st.write(corrigida)
    st.download_button(
        "📥 Baixar Transcrição Corrigida",
        corrigida,
        file_name="transcricao_corrigida.txt",
        mime="text/plain"
    )

# =========================
# EXPLICAR VÍDEO
# =========================
if st.button("🧠 Explique este Vídeo"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    explicacao = explicar_video(
        contexto_completo
    )

    st.write(explicacao)

# =========================
# REVISÃO
# =========================

if st.button("📋 Perguntas de Revisão"):

    contexto_completo = "\n".join([
        t["texto"]
        for t in st.session_state["textos"]
    ])

    with st.spinner(
        "🧠 Gerando perguntas..."
    ):

        perguntas = perguntas_revisao(
            contexto_completo
        )

    st.subheader(
        "📋 Perguntas de Revisão"
    )

    st.write(perguntas)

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
            f"⭐ Salvar {r['inicio']}"
    ):

            if (
                "favoritos"
                not in st.session_state
            ):
                st.session_state[
                    "favoritos"
                ] = []

            st.session_state[
                "favoritos"
            ].append(r)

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

# =========================
# CHAT
# =========================

pergunta = st.text_input(
    "💬 Faça uma pergunta sobre o vídeo",
    key="chat_video"
)