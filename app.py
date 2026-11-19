# from os import path
from os import path
from os.path import samefile
from pathlib import Path
import re
from fastapi import FastAPI, File, HTTPException
from pydantic import HttpUrl
import count_ifc
from fastapi.responses import HTMLResponse, FileResponse


app = FastAPI()
SAMPLES = Path(__file__).resolve().parent / 'samples'

def ifc_path(model :str) -> Path:
    path = (SAMPLES / model).resolve()
    if path.parent != SAMPLES.resolve() or not path.is_file() :
        raise ValueError("模型不存在")
    return path

def open_model(model :str) -> str :
    try :
        return str(ifc_path(model))
    except ValueError :
        raise HTTPException(status_code=404, detail="模型不存在")

@app.get('/') 
def root() :
    return {"message" : "ok"}

@app.get('/echo')
def echo(q:str) :
    return {"q" : q}

@app.get('/api/ask') 
def ask(model :str, q :str) :
   return {"answer" : count_ifc.answer(open_model(model),q)}

@app.get('/api/summary') 
def summary(model :str) :
   return count_ifc.summarise(open_model(model))

@app.get('/api/storeys')
def storeys(model: str) :
   return count_ifc.storeys(open_model(model))

@app.get('/api/spaces')
def spaces(model :str) :
    return count_ifc.spaces(open_model(model))

@app.get('/page', response_class=HTMLResponse)
def page() :
    return FileResponse(Path(__file__).resolve().parent / "index.html")

@app.get("/script.js") 
def script() :
    return FileResponse(Path(__file__).resolve().parent / "script.js")
