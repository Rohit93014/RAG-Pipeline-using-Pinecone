import os
import tempfile

import streamlit as st

from rag import get_qa_chain


st.set_page_config(
    page_title="RAG Pipeline",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 RAG Pipeline using Pinecone + Gemini")


# ---------------- Sidebar ---------------- #

st.sidebar.header("Configuration")

gemini_api_key = st.sidebar.text_input(
    "Gemini API Key",
    type="password"
)

uploaded_files = st.sidebar.file_uploader(
    "Upload PDF(s)",
    type=["pdf"],
    accept_multiple_files=True
)

process = st.sidebar.button("Process Documents")

st.sidebar.markdown("---")

clear_chat = st.sidebar.button("Clear Chat")


# ---------------- Session State ---------------- #

if "qa" not in st.session_state:
    st.session_state.qa = None

if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------- Process Documents ---------------- #

if process:

    if not gemini_api_key:

        st.sidebar.error("Enter Gemini API Key")

    elif not uploaded_files:

        st.sidebar.error("Upload PDF")

    else:

        with st.spinner("Processing Documents..."):

            qa_chain = None

            for pdf in uploaded_files:

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as temp_file:

                    temp_file.write(pdf.read())

                    temp_pdf_path = temp_file.name

                qa_chain = get_qa_chain(
                    temp_pdf_path,
                    gemini_api_key
                )

            st.session_state.qa = qa_chain

        st.sidebar.success("Documents Processed Successfully")


# ---------------- Clear Chat ---------------- #

if clear_chat:

    st.session_state.messages = []


# ---------------- Chat History ---------------- #

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ---------------- Chat ---------------- #

query = st.chat_input("Ask your question...")

if query:

    if st.session_state.qa is None:

        st.warning("Please Process Documents First.")

    else:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": query
            }
        )

        with st.chat_message("user"):

            st.markdown(query)

        with st.spinner("Thinking..."):

            response = st.session_state.qa.invoke(
                {
                    "query": query
                }
            )

        answer = response["result"]

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        with st.chat_message("assistant"):

            st.markdown(answer)

            if "source_documents" in response:

                st.markdown("---")

                st.markdown("### 📄 Sources")

                for doc in response["source_documents"]:

                    metadata = doc.metadata

                    st.write(
                        f"**Document:** {metadata.get('document_name')}"
                    )

                    st.write(
                        f"**Page:** {metadata.get('page')}"
                    )

                    st.write(
                        f"**Chunk ID:** {metadata.get('chunk_id')}"
                    )

                    st.write("---")