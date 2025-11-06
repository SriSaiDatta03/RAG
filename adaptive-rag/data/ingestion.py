import os
from dotenv import load_dotenv
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import WebBaseLoader
from src.models.model import embedding_model

load_dotenv()

def create_vectorstore():
    chroma_path="./chroma_langchain_db"

    if os.path.exists(chroma_path):
        print("Loading existing vectorstore...")
        vectorstore=Chroma(
            persist_directory=chroma_path,
            embedding_function=embedding_model,
            collection_name="rag-chroma",
        )
        return vectorstore.as_retriever()
    else:
        print("Creating new vectorstore...")
        urls=[
            "https://lilianweng.github.io/posts/2023-06-23-agent/",
            "https://lilianweng.github.io/posts/2023-03-15-prompt-engineering/",
            "https://lilianweng.github.io/posts/2023-10-25-adv-attack-llm/",
        ]

        docs=[WebBaseLoader(url).load() for url in urls]
        docs_list=[item for sublist in docs for item in sublist]

        text_splitter=RecursiveCharacterTextSplitter.from_tiktoken_encoder(
            chunk_size=250,
            chunk_overlap=20,
        )
        docs_split=text_splitter.split_documents(docs_list)

        vectorstore=Chroma.from_documents(
            documents=docs_split,
            collection_name="rag-chroma",
            embedding=embedding_model,
            persist_directory=chroma_path,
        )
        print("Vector store created!")
    return vectorstore.as_retriever()

retriever = create_vectorstore()