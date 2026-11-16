from fastapi import FastAPI
app = FastAPI()

@app.get('/') 
def root() :
    return {"message" : "ok"}

@app.get('/echo')
def echo(q:str) :
    return {"q" : q}

