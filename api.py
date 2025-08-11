from typing import Optional
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from utils.workers import task_queue, start_worker_thread
from services.db import get_last_requests
import time

app = FastAPI()
start_worker_thread()

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/submit", response_class=HTMLResponse)
def submit(
    request: Request,
    operation: str = Form(...),
    arg1: int = Form(...),
    arg2: Optional[str] = Form(None),
):
    if operation == "pow":
        args = [arg1, int(arg2)] if arg2 else []
    else:
        args = [arg1]

    task_queue.put((operation, args))

    # Așteptăm puțin ca workerul să proceseze (simulat!)
    time.sleep(0.5)

    # Extragem rezultatul cel mai recent pentru acea operație + args
    last_results = get_last_requests(limit=1)
    result = None
    if last_results:
        last = last_results[0]
        if last["operation"] == operation and last["args"] == args:
            result = last["result"]

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "submitted": True,
            "operation": operation,
            "args": args,
            "result": result
        }
    )
