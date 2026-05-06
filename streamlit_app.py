import streamlit as st
import requests
 
st.title("Medical AI Assistant")
 
if "chat" not in st.session_state:
    st.session_state.chat = []
 
user_input = st.text_input("Message")
 
if st.button("Send"):
    response = requests.post("http://localhost:8000/chat", params={"query": user_input})
    data = response.json()
    answer = data.get("answer", str(data))
 
    st.session_state.chat.append(("user", user_input))
    st.session_state.chat.append(("bot", answer))
 
for role, msg in st.session_state.chat:
    if role == "user":
        st.markdown(f"🟢 **You:** {msg}")
    else:
        st.markdown(f"⚪ **Bot:** {msg}")
 