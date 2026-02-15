import streamlit as st
import requests
import json


st.set_page_config(page_title="Customer Support AI Assistant")

st.title("Customer Support AI Assistant")

with st.chat_message("assistant"):
    st.text("Hello! How can I help you?")
    
if "chat_history" not in st.session_state :
    st.session_state["chat_history"] = []

for chat in st.session_state["chat_history"]:
    with st.chat_message(chat["role"]):
        st.text(chat["content"])    
    
user_input = st.chat_input()


if user_input:
    st.session_state["chat_history"].append({
        "role":"user","content":user_input
    })
    with st.chat_message("user"):
        st.text(user_input)
    
    data = {"message": user_input}
    res = requests.post(url="http://127.0.0.1:8000/chat",data=json.dumps(data))
    response = json.loads(res.content)["reply"]
    
    st.session_state["chat_history"].append({
        "role":"assistant","content":response
    })
    with st.chat_message("assistant"):
        st.text(response)
    
    