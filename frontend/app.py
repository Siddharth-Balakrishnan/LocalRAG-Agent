import streamlit as st
import requests
import uuid

st.set_page_config(page_title="LocalRAG-Agent", page_icon="🤖")

st.title("LocalRAG-Agent")
st.write("Query your local documents with Ollama + LlamaIndex.")

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
    try:
        # Create a session in the backend using dummy user
        requests.post("http://localhost:8000/session/create", json={"user_id": "demo_user"})
    except Exception as e:
        st.error(f"Could not connect to backend: {e}")

query = st.text_input("Ask a question about your documents:")
if st.button("Ask") and query:
    with st.spinner("Fetching answer..."):
        try:
            resp = requests.post(
                "http://localhost:8000/chat", 
                json={"session_id": st.session_state.session_id, "query": query}
            )
            if resp.status_code == 200:
                answer = resp.json().get("response", "No answer returned.")
                st.success("Success!")
                st.write("### Answer")
                st.write(answer)
            else:
                st.error(f"Error {resp.status_code}: {resp.text}")
        except Exception as e:
            st.error(f"Failed to query backend: {e}")
