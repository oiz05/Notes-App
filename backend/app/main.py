from fastapi import FastAPI as fa
app = fa()
@app.get("/")
def hello():
    return {"message": "Hello World"}