from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from connection import send_ride_event


app = FastAPI()


# Allow our HTML application to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.mount("/static", StaticFiles(directory="app"), name="static")


@app.get("/")
def home():
    return FileResponse("app/index.html")


@app.post("/generate-ride")
def generate_ride():
    ride = send_ride_event()
    return ride


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)