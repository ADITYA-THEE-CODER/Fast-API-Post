from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome"}

@app.post("/message")
def message():
    return {"reply": "Message received"}
