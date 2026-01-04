from fastapi import FastAPI #impport fast api engine

app = FastAPI(title = "Project Pal") #create api instance

@app.get("/") #route for GET requests

def health_check():
  return {"status": "API running"} #JSON respons sent to client