
import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_classic.chains import RetrievalQA

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file")


def get_llm_chain(vectorstore):

    llm = ChatGroq(
        model="qwen/qwen3.8-27b",
        groq_api_key=GROQ_API_KEY,
        temperature=0.5
    )

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 3}
    )

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True
    )

    return qa_chain
