from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Hello, World!"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/add/{a}/{b}")
def add(a: int, b: int):
    return {"result": a - b}


@app.get("/files/{filename}")
def read_file(filename: str):
    with open(f"./{filename}") as f:
        return {"content": f.read()}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
