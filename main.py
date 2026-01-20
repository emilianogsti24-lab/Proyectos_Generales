from fastapi import FastAPI,Query,Path

app = FastAPI()

@app.get("/")#decorador,sirve para definir la ruta
@app.get("/home")

def inicio():
    return{"Saludo":"Hola"}
