import streamlit as st
from components.upload import render_uploader
from components.history_download import render_history_download
from components.chat_ui import render_chat


st.set_page_config(page_title="RAG ChatBot")
st.title("RAG PDF ChatBot")




render_uploader()
render_chat()
render_history_download()
