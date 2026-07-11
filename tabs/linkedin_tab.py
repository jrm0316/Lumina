import streamlit as st

from linkedin import (
    gerar_post_linkedin,
    titulo_linkedin
)

def render_linkedin():
    st.header("💼 Central LinkedIn")

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "📝 Gerar Post",
            key="linkedin_post"
        ):

            contexto_completo = "\n".join([
                t["texto"]
                for t in st.session_state["textos"]
            ])

            with st.spinner(
                "💼 Gerando post..."
            ):

                post = gerar_post_linkedin(
                    contexto_completo
                )

            st.subheader(
                "📝 Post LinkedIn"
            )

            st.write(post)

    with col2:

        if st.button(
            "🏷️ Títulos",
            key="linkedin_titulos"
        ):

            contexto_completo = "\n".join([
                t["texto"]
                for t in st.session_state["textos"]
            ])

            with st.spinner(
                "🏷️ Gerando títulos..."
            ):

                titulos = titulo_linkedin(
                    contexto_completo
                )

            st.subheader(
                "🏷️ Títulos"
            )

            st.write(titulos)