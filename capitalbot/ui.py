import streamlit as st

from capitalbot.bot import CapitalBot
from capitalbot.config import Settings
from capitalbot.knowledge import TOPIC_SUGGESTIONS


def _apply_css():
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(135deg, #0f172a 0%, #111827 100%);
            color: #e5e7eb;
        }
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }
        div[data-testid="stSidebar"] {
            background: rgba(15, 23, 42, 0.95);
        }
        .card {
            background: rgba(30, 41, 59, 0.8);
            border: 1px solid rgba(148, 163, 184, 0.2);
            border-radius: 16px;
            padding: 1rem;
            margin-bottom: 1rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_app():
    _apply_css()
    st.set_page_config(page_title="CapitalBot", page_icon="", layout="wide")

    settings = Settings()

    with st.sidebar:
        st.title("CapitalBot")
        st.caption("Mentor de calouros universitários")

        if settings.llm_provider == "fallback" or not settings.has_openai_key:
            st.warning("Modo local ativo: sem chave de API configurada.")

        st.markdown("---")
        st.subheader("Dicas rápidas")
        for topic in TOPIC_SUGGESTIONS:
            if st.button(topic, key=f"tip_{topic}"):
                st.session_state.pending_prompt = topic

    st.markdown(
        """
        <div class='card'>
            <h2 style='margin-bottom: 0.2rem;'>Bem-vindo ao CapitalBot</h2>
            <p>Seu mentor universitário para adaptação, estudo, carreira e desenvolvimento pessoal.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if "bot" not in st.session_state:
        st.session_state.bot = CapitalBot()

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Oi! Sou o CapitalBot. Como posso te ajudar hoje como calouro(a) universitário(a)?",
            }
        ]

    if "pending_prompt" in st.session_state and st.session_state.pending_prompt:
        prompt = st.session_state.pending_prompt
        del st.session_state.pending_prompt
    else:
        prompt = st.chat_input("Pergunte sobre faculdade, estudos, carreira, dinheiro ou bem-estar...")

    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)

        with st.spinner("Pensando em uma resposta útil..."):
            answer = st.session_state.bot.ask(prompt)

        st.session_state.messages.append({"role": "assistant", "content": answer})
        with st.chat_message("assistant"):
            st.write(answer)

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])