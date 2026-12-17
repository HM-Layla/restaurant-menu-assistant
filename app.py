import streamlit as st

from llm import ask
from main import MENU, SYSTEM_PROMPT

st.set_page_config(page_title="Le Petit Jasmin - Menu assistant", page_icon="🍽️")
st.title("🍽️ Le Petit Jasmin")
st.caption("Ask me anything about our menu: dishes, prices, allergens, opening hours.")

with st.sidebar:
    st.header("Our menu")
    st.text(MENU)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if question := st.chat_input("Your question..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = ask(SYSTEM_PROMPT, question)
        st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
