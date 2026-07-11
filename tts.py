from gtts import gTTS

def gerar_audio_resposta(
    texto,
    idioma="pt"
):

    tts = gTTS(
        text=texto,
        lang=idioma
    )

    arquivo = "audio_resumo.mp3"

    tts.save(
        arquivo
    )

    return arquivo

def gerar_audio(texto, idioma="pt"):

    arquivo = "saida_audio.mp3"

    tts = gTTS(
        text=texto[:5000],
        lang=idioma
    )

    tts.save(arquivo)

    return arquivo

import streamlit as st

def mostrar_audio(
    texto,
    nome_arquivo
):

    arquivo = f"{nome_arquivo}.mp3"

    tts = gTTS(
        text=texto[:5000],
        lang="pt"
    )

    tts.save(arquivo)

    with open(
        arquivo,
        "rb"
    ) as f:

        dados = f.read()

    st.audio(
        dados,
        format="audio/mp3"
    )

    st.download_button(
        "🎙️ Baixar Áudio",
        dados,
        file_name=arquivo
    )

