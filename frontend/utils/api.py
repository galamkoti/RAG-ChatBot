import requests
from config import BACKEND_API_URL

def upload_pdfs_api(files):
    files_upload=[("files",(f.name,f.read(),"application/pdf")) for f in files]
    return requests.post(f"{BACKEND_API_URL}/upload_pdfs",files=files_upload)

def ask_question(question):
    return requests.post(f"{BACKEND_API_URL}/ask",data={"question":question})
