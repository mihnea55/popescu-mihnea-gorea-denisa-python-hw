from api import app
from utils.workers import start_worker_thread, stop_event
import uvicorn


if __name__ == "__main__":
    print("Starting background worker...")
    start_worker_thread()
    try:
        uvicorn.run(app, host="127.0.0.1", port=8000)
    finally:
        stop_event.set()
        print("Server shutting down. Worker will stop gracefully.")
