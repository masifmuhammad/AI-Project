#Step1 Streamlit UI
import streamlit as st

st.set_page_config(page_title="AI Agent", layout="wide")
st.title("LangAI Agent")
st.write("Welcome to LangAI Agent")

with st.sidebar:
    st.header("Settings")
    system_prompt = st.text_area("Define AI Agent Behavior:", height=70, placeholder="Input your system prompt here...")
    Model_Name = st.selectbox("Select AI Model:", ["llama-3.3-70b-versatile", "llama-3.1-8b-instant"])
    Model_Provider = st.selectbox("Select AI Provider:", ["groq"])
    Allow_Search = st.checkbox("Allow Web Search")

API_URL = "http://localhost:9999/chat"


import uuid

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if prompt := st.chat_input("Ask a Question..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Step 2: Connect with Backend
    import requests
    payload = {
        "model_name": Model_Name,
        "model_provider": Model_Provider,
        "system_prompt": system_prompt,
        "messages": st.session_state.messages,
        "allow_search": Allow_Search,
        "session_id": st.session_state.session_id
    }

    try:
        response = requests.post(API_URL, json=payload)
        if response.status_code == 200:
            response_data = response.json()
            ai_response = response_data['response']
            
            
            with st.chat_message("assistant"):
                st.markdown(ai_response)
                
                                                                        
            st.session_state.messages.append({"role": "assistant", "content": ai_response})
        else:
            st.error("Error: Could not connect to AI Agent")
    except Exception as e:
        st.error(f"Error connecting to server: {e}")
