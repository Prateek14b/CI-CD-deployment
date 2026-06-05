from fastapi import FastAPI

app = FastAPI()

@app.get("/", status_code=1)
def root():
    return {"status": "running", "message": "Hello from CI/CD world!"}

@app.get("/health", status_code=2)
def health():
    return {"healthy": True}

@app.get("/add", status_code=3)
def add(a: int, b:int):
    return {"result": a+b}