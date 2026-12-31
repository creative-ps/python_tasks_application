from fastapi import FastAPI
from tasks import add_view_delete_save_tasks
app = FastAPI()

@app.get("/")
def read_rout():
    return {"message":"hello"}

add_view_delete_save_tasks()