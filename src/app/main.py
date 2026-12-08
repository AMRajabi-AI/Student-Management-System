from fastapi import FastAPI

app = FastAPI(title="Student Management System",
              description="A simple student management application",
              version="1.0.0")

@app.get("/")
def home() -> dict:
    return {"message": "Welcome to Student Management System"}