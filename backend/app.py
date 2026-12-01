
from fastapi import FastAPI,UploadFile,Form,File,Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from module.load_vectorstore import load_vectorstore
from module.llm import get_llm_chain
from module.query_handler import query_chain
from logger import logger

app = FastAPI(
    title="My First FastAPI App",
    description="A simple FastAPI application",
    version="1.0.0"
)

#allow frontend


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.middleware("http")
async def catch_exception_middleware(request:Request,call_next):
    try:
        return await call_next(request)
    except Exception as exc:
        logger.exception("UNHANDLED EXCEPTION")
        return JSONResponse(status_code=500,content={"error":str(exc)})


@app.post("/upload_pdfs/")
async def upload_pdfs(files:List[UploadFile]=File(...)):
    try:
        logger.info(f"received {len(files)} files")
        load_vectorstore(files)
        logger.info("documents added to chroma")
        return {"message":"Files processed and vectorstore updated"}
    except Exception as e:
        logger.exception("Error during pdf upload")
        return JSONResponse(status_code=500,content={"error":str(e)})

@app.post("/ask/")
async def ask_question(question:str=Form(...)):
    try:
        logger.info(f"user query:{question}")
        from langchain_chroma import Chroma
        from langchain_huggingface import HuggingFaceEmbeddings
        from module.load_vectorstore import PERSIST_DIR

        vectorstore=Chroma(
            persist_directory=PERSIST_DIR,
            embedding_function=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        )
        chain=get_llm_chain(vectorstore)
        result=query_chain(chain,question)
        logger.info("query successful")
        return result
    except Exception as e:
        logger.exception("error processing question")
        return JSONResponse(status_code=500,content={"error":str(e)})


@app.get("/")
def home():
    return {"message": "Welcome to FastAPI!"}

@app.get("/health")
def health_check():
    return {"status": "OK"}

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Hello, {name}!"}
