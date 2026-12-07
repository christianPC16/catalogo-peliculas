from fastapi import FastAPI

app = FastAPI(title="API Catálogo de Películas")

@app.get("/hola")
def hola() -> dict:
    return {"mensaje": "Hola Mundo"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)