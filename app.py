import streamlit as st
from llm_gateway import LLMGateway

st.set_page_config(
    page_title="LLM Gateway",
    page_icon="🤖"
)

st.title("LLM Gateway with Smart Fallback")

@st.cache_resource
def load_gateway():
    return LLMGateway()

gateway = load_gateway()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Ask something...")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):

        try:
            response = gateway.generate_response(prompt)
            st.write(response)

            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })

        except Exception as e:
            st.error(str(e))