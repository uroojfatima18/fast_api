from fastapi import FastAPI

app=FastAPI()

@app.get("/hello")
def hello():
    return {"message":"hello! my name is Urooj fatima"}

import uvicorn
uvicorn.run(app,host = "0.0.0.0", port =8000)    