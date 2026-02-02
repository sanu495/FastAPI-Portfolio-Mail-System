from fastapi import FastAPI
from email_controller import router
from fastapi.staticfiles import StaticFiles
import uvicorn

app = FastAPI()

app.mount("/static", StaticFiles(directory="templates"), name="static")

app.include_router(router)

if __name__ =="__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
