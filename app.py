# =========================
# Imports
# =========================
import streamlit as st
from router import run_router


# =========================
# Configuration
# =========================

st.set_page_config(
    page_title="ShopAssist AI",
    page_icon="🛍️",
    layout="centered"
)


# =========================
# Session state
# =========================

if "messages" not in st.session_state:
    st.session_state.messages = []


# =========================
# Header
# =========================

st.title("🛍️ ShopAssist AI")

st.caption(
    "AI shopping assistant powered by SQL Agent + RAG Agent"
)


# =========================
# Display conversation
# =========================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        if message["role"] == "assistant":

            if "route" in message:
                st.caption(
                    f"🤖 Agent: **{message['route'].upper()}**"
                )

            st.markdown(message["content"])

        else:

            st.markdown(message["content"])


# =========================
# Chat input
# =========================

question = st.chat_input(
    "Ask something about products, sales or customer reviews..."
)


# =========================
# Process question
# =========================

if question:

    # -------------------------
    # User message
    # -------------------------

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    # -------------------------
    # AI response
    # -------------------------

    with st.chat_message("assistant"):

        with st.spinner("ShopAssist AI is thinking..."):

            try:

                route, answer = run_router(question)

                st.caption(
                    f"🤖 Agent: **{route.upper()}**"
                )

                st.markdown(answer)

                # Save response
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer,
                        "route": route
                    }
                )

            except Exception as e:

                error_message = f"❌ An error occurred: {e}"

                st.error(error_message)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": error_message,
                        "route": "error"
                    }
                )