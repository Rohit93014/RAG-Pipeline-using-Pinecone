import os

from pinecone import Pinecone, ServerlessSpec

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.vectorstores import Pinecone as LangchainPinecone
from langchain.chains import RetrievalQA

from utils import (
    load_documents,
    split_documents,
    add_metadata,
    get_embedding_model
)

from dotenv import load_dotenv

load_dotenv()


PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME")


def get_qa_chain(pdf_path, gemini_api_key):

    embeddings = get_embedding_model()

    pc = Pinecone(api_key=PINECONE_API_KEY)

    # Create index if it doesn't exist
    existing_indexes = [index.name for index in pc.list_indexes()]

    if PINECONE_INDEX_NAME not in existing_indexes:

        pc.create_index(
            name=PINECONE_INDEX_NAME,
            dimension=384,
            metric="cosine",
            spec=ServerlessSpec(
                cloud="aws",
                region="us-east-1"
            )
        )

    documents = load_documents(pdf_path)

    chunks = split_documents(documents)

    for chunk in chunks[:5]:
        print(chunk.metadata)

    document_name = os.path.basename(pdf_path)

    chunks = add_metadata(
        chunks,
        document_name
    )

    vectorstore = LangchainPinecone.from_documents(
        documents=chunks,
        embedding=embeddings,
        index_name=PINECONE_INDEX_NAME
    )

    retriever = vectorstore.as_retriever(
        search_kwargs={
            "k": 3
        }
    )

    llm = ChatGoogleGenerativeAI(
        google_api_key=gemini_api_key,
        model="gemini-2.5-flash",
        temperature=0
    )

    qa = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True
    )

    return qa