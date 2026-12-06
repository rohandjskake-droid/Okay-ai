from typing import Any, cast
import streamlit as st
from groq import Groq

st.set_page_config(page_title="Okay AI", page_icon="🤖")
st.title("Okay AI")
st.caption("Fast, smart, and friendly AI assistant")

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are Okay AI, a smart, friendly, and helpful AI assistant."}
    ]

for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

if prompt := st.chat_input("Ask Okay AI anything..."):
    st.session_state.messages.append({"role": "user", "content": str(prompt)})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = cast(Any, client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=cast(Any, st.session_state.messages)
        ))
        reply = response.choices[0].message.content
        st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": str(reply)})
