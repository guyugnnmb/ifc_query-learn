from pathlib import Path
from fastapi import FastAPI, HTTPException
import count_ifc
from fastapi.responses import HTMLResponse, FileResponse


app = FastAPI()
SAMPLES = Path(__file__).resolve().parent / 'samples'

def ifc_path(model: str) -> Path:
    path = (SAMPLES / model).resolve()
    if path.parent != SAMPLES.resolve() or not path.is_file() or path.suffix.lower() != ".ifc":
        raise ValueError("模型不存在")
    return path

def open_model(model: str) -> str:
    try:
        return str(ifc_path(model))
    except ValueError:
        raise HTTPException(status_code=404, detail="模型不存在")

def run_ifc(func, model: str, *args):
    path = open_model(model)
    try:
        return func(path, *args)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get('/') 
def root() :
    return {"message" : "ok"}

@app.get('/echo')
def echo(q:str) :
    return {"q" : q}

@app.get('/api/models')
def models():
    if not SAMPLES.is_dir():
        return []
    return sorted(
        p.name for p in SAMPLES.iterdir()
        if p.is_file() and p.suffix.lower() == ".ifc"
    )

@app.get('/api/ask')
def ask(model: str, q: str):
    return {"answer": run_ifc(count_ifc.answer, model, q)}

@app.get('/api/summary')
def summary(model: str):
    return run_ifc(count_ifc.summarise, model)

@app.get('/api/storeys')
def storeys(model: str):
    return run_ifc(count_ifc.storeys, model)

@app.get('/api/spaces')
def spaces(model: str):
    return run_ifc(count_ifc.spaces, model)

@app.get('/page', response_class=HTMLResponse)
def page() :
    return FileResponse(Path(__file__).resolve().parent / "index.html")

@app.get("/script.js")
def script():
    return FileResponse(Path(__file__).resolve().parent / "script.js")

@app.get("/style.css")
def style():
    return FileResponse(Path(__file__).resolve().parent / "style.css")
