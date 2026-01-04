import streamlit as st
from controllers.pdf_controller import PDFController
import tempfile

def render():
    st.title("PDF Ingestor MVC (com Tradução PT-BR)")

    if "controller" not in st.session_state:
        st.session_state.controller = PDFController()

    uploaded = st.file_uploader("Upload PDF", type=["pdf"])

    if uploaded:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded.read())
            pdf_path = tmp.name

        with st.spinner("Extraindo e traduzindo conteúdo..."):
            st.session_state.controller.load_pdf(pdf_path)

        st.success("PDF carregado e traduzido com sucesso")

    controller = st.session_state.controller

    if controller.document:
        st.subheader("Editar páginas (tradução automática)")

        for i, page in enumerate(controller.document.pages):
            with st.expander(f"Página {i + 1}", expanded=False):
                edited = st.text_area(
                    f"Conteúdo da página {i + 1}",
                    value=page,
                    height=250,
                    key=f"page_{i}"
                )
                controller.update_page(i, edited)

        if st.button("Salvar Markdown"):
            controller.save_markdown()
            st.success("Arquivo output.md salvo na raiz do projeto")

