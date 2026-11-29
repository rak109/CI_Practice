from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return "In health route"


@app.get("/")
def Home():
    return "Hello CICD"

@app.get("/hello")
def hello():        
    return "Hello World"