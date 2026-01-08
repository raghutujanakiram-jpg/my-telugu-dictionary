import streamlit as st
import sqlite3
import re

st.set_page_config(page_title="Telugu Dictionary", page_icon="📖")
st.title("📖 Telugu Dictionary App")

def get_meaning(word):
    conn = sqlite3.connect('telugu_dict.db')
    c = conn.cursor()
    c.execute("SELECT meaning, synonyms FROM dictionary WHERE word=?", (word,))
    result = c.fetchone()
    conn.close()
    return result

user_input = st.text_input("Search Telugu word or proverb:", placeholder="Type here...")

if user_input:
    words = re.findall(r'[\u0c00-\u0c7f]+', user_input)
    for word in words:
        result = get_meaning(word)
        if result:
            meaning, synonyms = result
            with st.expander(f"🔍 {word}", expanded=True):
                st.write(f"**Meaning:** {meaning}")
                if synonyms: st.write(f"**Synonyms:** {synonyms}")
        else:
            st.info(f"'{word}' not found.")
