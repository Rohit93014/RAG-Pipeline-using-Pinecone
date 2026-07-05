from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings


def load_documents(pdf_path):

    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    return documents


def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    # Print metadata of first 5 chunks
    print("\n========== Chunk Metadata ==========\n")

    for i, chunk in enumerate(chunks[:5], start=1):
        print(f"Chunk {i}")
        print(chunk.metadata)
        print("-" * 50)

    return chunks


def add_metadata(chunks, document_name):

    updated_chunks = []

    for chunk_id, chunk in enumerate(chunks, start=1):

        chunk.metadata["document_name"] = document_name
        chunk.metadata["chunk_id"] = chunk_id

        updated_chunks.append(chunk)

    print("\n========== Updated Metadata ==========\n")

    for chunk in updated_chunks[:5]:
        print(chunk.metadata)

    return updated_chunks


def get_embedding_model():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings