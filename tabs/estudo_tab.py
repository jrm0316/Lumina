import streamlit as st

from estudo import (
    gerar_quiz,
    gerar_flashcards,
    gerar_faq,
    gerar_material_estudo,
    gerar_aula,
    gerar_plano_estudos
)

from pdf_generator import gerar_pdf
from docx_generator import gerar_docx
from anki_export import gerar_anki
from video import gerar_capitulos
from llm import resumir_por_capitulos

def render_estudo():
    st.header("📚 Central de Estudos")

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "📝 Gerar Quiz",
            key="quiz_estudo"
        ):

            contexto_completo = "\n".join([
                t["texto"]
                for t in st.session_state["textos"]
            ])

            with st.spinner(
                "📝 Gerando Quiz..."
            ):

                quiz = gerar_quiz(
                    contexto_completo
                )

                st.session_state["quiz"] = quiz
                st.session_state["historico_estudos"].append(
                    {
                        "tipo": "Quiz",
                        "conteudo": quiz
                    }
                )
                if st.session_state["quiz"]:

                    with st.expander(
                        "📝 Quiz",
                        expanded=True
                    ):

                        st.write(
                            st.session_state["quiz"]
                        )

                        st.download_button(
                            "⬇️ Baixar Quiz",
                            st.session_state["quiz"],
                            "quiz.txt"
                        )
                        arquivo_pdf = gerar_pdf(
                            st.session_state["quiz"],
                            "quiz.pdf"
                        )

                        with open(
                            arquivo_pdf,
                            "rb"
                        ) as pdf_file:

                            st.download_button(
                                "📄 Baixar PDF",
                                pdf_file,
                                "quiz.pdf",
                                mime="application/pdf"
                            )
    with col2:

        if st.button(
            "🃏 Flashcards",
            key="flashcards_estudo"
        ):

            contexto_completo = "\n".join([
                t["texto"]
                for t in st.session_state["textos"]
            ])

            with st.spinner(
                "🃏 Gerando Flashcards..."
            ):

                flashcards = gerar_flashcards(
                    contexto_completo
                )

            st.session_state[
                "flashcards"
            ] = flashcards

            with st.expander(
                "🃏 Flashcards",
                expanded=True
            ):

                st.write(
                    st.session_state[
                        "flashcards"
                    ]
                )

                arquivo_pdf = gerar_pdf(
                    st.session_state[
                        "flashcards"
                    ],
                    "flashcards.pdf"
                )

                with open(
                    arquivo_pdf,
                    "rb"
                ) as pdf_file:

                    st.download_button(
                        "📄 Baixar PDF",
                        pdf_file,
                        "flashcards.pdf",
                        mime="application/pdf"
                    )

                arquivo_anki = gerar_anki(
                    st.session_state[
                        "flashcards"
                    ],
                    "flashcards_anki.txt"
                )

                with open(
                    arquivo_anki,
                    "rb"
                ) as anki_file:

                    st.download_button(
                        "🧠 Exportar Anki",
                        anki_file,
                        "flashcards_anki.txt"
                    )
                arquivo_docx = gerar_docx(
                    st.session_state[
                        "flashcards"
                    ],
                    "flashcards.docx"
                )

                with open(
                    arquivo_docx,
                    "rb"
                ) as docx_file:

                    st.download_button(
                        "📄 Baixar DOCX",
                        docx_file,
                        "flashcards.docx"
                    )
    
    with col1:

        if st.button(
            "📖 FAQ",
            key="faq_estudo"
        ):

            contexto_completo = "\n".join([
                t["texto"]
                for t in st.session_state["textos"]
            ])

            with st.spinner(
                "📖 Gerando FAQ..."
            ):

                faq = gerar_faq(
                    contexto_completo
                )

                st.session_state["faq"] = faq
                st.session_state["historico_estudos"].append(
                    {
                        "tipo": "FAQ",
                        "conteudo": faq
                    }
                )

                st.subheader(
                    "📖 FAQ"
                )

                st.write(
                    st.session_state["faq"]
                )

                arquivo_pdf = gerar_pdf(
                    st.session_state["faq"],
                    "faq.pdf"
                )

                with open(
                    arquivo_pdf,
                    "rb"
                ) as pdf_file:

                    st.download_button(
                        "📄 Baixar PDF",
                        pdf_file,
                        "faq.pdf",
                        mime="application/pdf"
                    )

                arquivo_docx = gerar_docx(
                    st.session_state["faq"],
                    "faq.docx"
                )

                with open(
                    arquivo_docx,
                    "rb"
                ) as docx_file:

                    st.download_button(
                        "📝 Baixar DOCX",
                        docx_file,
                        "faq.docx"
                    )
            '''arquivo_pdf = gerar_pdf(
                faq,
                "faq.pdf"
            )

            with open(
                arquivo_pdf,
                "rb"
            ) as pdf_file:

                st.download_button(
                    "📄 Baixar PDF",
                    pdf_file,
                    "faq.pdf",
                    mime="application/pdf"
                )

            arquivo_docx = gerar_docx(
                faq,
                "faq.docx"
            )

            with open(
                arquivo_docx,
                "rb"
            ) as docx_file:

                st.download_button(
                    "📝 Baixar DOCX",
                    docx_file,
                    "faq.docx"
                )'''

        if st.button(
            "🎓 Aula Completa",
            key="aula_estudo"
        ):

            contexto_completo = "\n".join([
                t["texto"]
                for t in st.session_state["textos"]
            ])

            with st.spinner(
                "🎓 Gerando Aula..."
            ):

                aula = gerar_aula(
                    contexto_completo
                )

                st.session_state["aula"] = aula

                st.subheader(
                    "🎓 Aula Completa"
                )

                st.write(
                    st.session_state["aula"]
                )

                arquivo_pdf = gerar_pdf(
                    st.session_state["aula"],
                    "aula.pdf"
                )

                with open(
                    arquivo_pdf,
                    "rb"
                ) as pdf_file:

                    st.download_button(
                        "📄 Baixar PDF",
                        pdf_file,
                        "aula.pdf",
                        mime="application/pdf"
                    )

                arquivo_docx = gerar_docx(
                    st.session_state["aula"],
                    "aula.docx"
                )

                with open(
                    arquivo_docx,
                    "rb"
                ) as docx_file:

                    st.download_button(
                        "📝 Baixar DOCX",
                        docx_file,
                        "aula.docx"
                    )

    with col2:

        if st.button(
            "🗓️ Plano de Estudos",
            key="plano_estudo"
        ):

            contexto_completo = "\n".join([
                t["texto"]
                for t in st.session_state["textos"]
            ])

            with st.spinner(
                "🗓️ Gerando Plano de Estudos..."
            ):

                plano = gerar_plano_estudos(
                    contexto_completo
                )

                st.session_state["plano"] = plano
                st.session_state["historico_estudos"].append(
                    {
                        "tipo": "Plano",
                        "conteudo": plano
                    }
                )

                st.subheader(
                    "🗓️ Plano de Estudos"
                )

                st.write(
                    st.session_state["plano"]
                )

                arquivo_pdf = gerar_pdf(
                    st.session_state["plano"],
                    "plano_estudos.pdf"
                )

                with open(
                    arquivo_pdf,
                    "rb"
                ) as pdf_file:

                    st.download_button(
                        "📄 Baixar PDF",
                        pdf_file,
                        "plano_estudos.pdf",
                        mime="application/pdf"
                    )

                arquivo_docx = gerar_docx(
                    st.session_state["plano"],
                    "plano_estudos.docx"
                )

                with open(
                    arquivo_docx,
                    "rb"
                ) as docx_file:

                    st.download_button(
                        "📝 Baixar DOCX",
                        docx_file,
                        "plano_estudos.docx"
                    )

        if st.button(
            "📚 Material de Estudo",
            key="material_estudo"
        ):

            contexto_completo = "\n".join([
                t["texto"]
                for t in st.session_state["textos"]
            ])

            with st.spinner(
                "📚 Gerando Material..."
            ):

                material = gerar_material_estudo(
                    contexto_completo
                )

                st.session_state["material"] = material
                st.session_state["historico_estudos"].append(
                    {
                        "tipo": "Material",
                        "conteudo": material
                    }
                )

                st.subheader(
                    "📚 Material de Estudo"
                )

                st.write(
                    st.session_state["material"]
                )

                st.divider()

                st.subheader(
                    "📚 Histórico de Estudos"
                )

                for item in reversed(
                    st.session_state["historico_estudos"]
                ):

                    with st.expander(
                        item["tipo"]
                    ):

                        st.write(
                            item["conteudo"]
                        )

                arquivo_pdf = gerar_pdf(
                    st.session_state["material"],
                    "material_estudo.pdf"
                )

                with open(
                    arquivo_pdf,
                    "rb"
                ) as pdf_file:

                    st.download_button(
                        "📄 Baixar PDF",
                        pdf_file,
                        "material_estudo.pdf",
                        mime="application/pdf"
                    )

                arquivo_docx = gerar_docx(
                    st.session_state["material"],
                    "material_estudo.docx"
                )

                with open(
                    arquivo_docx,
                    "rb"
                ) as docx_file:

                    st.download_button(
                        "📝 Baixar DOCX",
                        docx_file,
                        "material_estudo.docx"
                    )
                    
        if st.button(
            "📑 Resumo por Capítulos",
            key="resumo_capitulos"
        ):

            contexto_completo = "\n".join([
                t["texto"]
                for t in st.session_state["textos"]
            ])

            with st.spinner(
                "📑 Gerando resumo por capítulos..."
            ):

                capitulos = gerar_capitulos(
                    st.session_state["textos"]
                )

                resumo = resumir_por_capitulos(
                    capitulos
                )

            st.subheader(
                "📑 Resumo por Capítulos"
            )

            st.write(
                resumo
            )