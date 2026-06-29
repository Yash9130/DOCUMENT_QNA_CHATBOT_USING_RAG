import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Enterprise Knowledge Assistant",
    page_icon="🤖",
    layout="wide"
)

# ==========================================
# Session State
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "documents_uploaded" not in st.session_state:
    st.session_state.documents_uploaded = False


# ==========================================
# Header
# ==========================================

st.title("🤖 Enterprise Knowledge Assistant")

st.markdown(
    """
Upload one or more documents and ask questions using
**Retrieval-Augmented Generation (RAG)**.
"""
)


# ==========================================
# Sidebar
# ==========================================

with st.sidebar:

    st.header("📂 Upload Documents")

    uploaded_files = st.file_uploader(
        "Upload PDF / DOCX / TXT",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True
    )

    if st.button("📤 Upload Documents"):

        if uploaded_files:

            with st.spinner("Uploading and indexing documents..."):

                files = []

                for file in uploaded_files:

                    files.append(
                        (
                            "files",
                            (
                                file.name,
                                file.getvalue()
                            )
                        )
                    )

                try:

                    response = requests.post(
                        f"{API_URL}/upload",
                        files=files
                    )

                    if response.status_code == 200:

                        result = response.json()

                        st.success(result["message"])

                        st.info(
                            f"""
Documents Uploaded : {result['documents_uploaded']}

Chunks Added : {result['chunks_added']}

Total Chunks : {result['total_chunks']}
"""
                        )

                        st.session_state.documents_uploaded = True

                        st.session_state.messages = []

                    else:

                        st.error(response.text)

                except requests.exceptions.ConnectionError:

                    st.error("❌ FastAPI server is not running.")

        else:

            st.warning("Please select at least one file.")

    st.divider()

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = []

        st.rerun()


# ==========================================
# Chat History
# ==========================================

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        st.markdown(msg["content"])


# ==========================================
# Chat Section
# ==========================================

if st.session_state.documents_uploaded:

    question = st.chat_input(
        "Ask a question about your documents..."
    )

    if question:

        st.session_state.messages.append(

            {
                "role": "user",
                "content": question
            }

        )

        with st.chat_message("user"):

            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                try:

                    response = requests.post(

                        f"{API_URL}/ask",

                        json={
                            "question": question
                        }

                    )

                    if response.status_code == 200:

                        result = response.json()

                        answer = result["answer"]

                        sources = result.get("sources", [])

                        # Show Answer
                        st.markdown(answer)

                        # Show Sources only if answer exists
                        if sources:

                            st.markdown("### 📄 Source")

                            for source in sources:

                                st.write(
                                    f"• **{source['document']}** (Page {source['page']})"
                                )

                        # Save chat history
                        st.session_state.messages.append(
                            {
                                "role": "assistant",
                                "content": answer
                            }
                        )

                    else:

                        st.error(response.text)

                except requests.exceptions.ConnectionError:

                    st.error("❌ Backend server is not running.")

else:

    st.info("👈 Upload documents to begin chatting.")