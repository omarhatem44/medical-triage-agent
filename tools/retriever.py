from langchain_community.document_loaders import DirectoryLoader



from langchain_community.vectorstores import (
    FAISS
)

from langchain_huggingface import (
    HuggingFaceEmbeddings
)

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

DOCUMENTS_PATH = "medical_docs"


embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def build_vectorstore():

    loader = DirectoryLoader(
        DOCUMENTS_PATH,
        glob="*.txt"
    )

    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(
        documents
    )

    vectorstore = FAISS.from_documents(
        chunks,
        embeddings
    )

    return vectorstore


vectorstore = build_vectorstore()


retriever = vectorstore.as_retriever(
    search_kwargs={
        "k": 3
    }
)


def retrieve_medical_context(
    symptoms: str
):

    docs = retriever.invoke(
        symptoms
    )

    context = "\n\n".join(
        [
            doc.page_content
            for doc in docs
        ]
    )

    return context