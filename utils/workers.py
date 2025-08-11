from queue import Queue
from threading import Thread, Event
from services.math_ops import pow_func, fib_func, fact_func
from services.db import log_request

task_queue = Queue()
stop_event = Event()

def worker():
    print("[Worker] Started")
    while not stop_event.is_set():
        try:
            task = task_queue.get(timeout=1)
            operation, args = task
            print(f"[Worker] Processing {operation}({args})")
            if operation == "pow":
                result = pow_func(*args)
            elif operation == "fib":
                result = fib_func(*args)
            elif operation == "fact":
                result = fact_func(*args)
            else:
                result = "Invalid operation"
            log_request(operation, args, result)
            print(f"[Worker] Finished: {result}")
            task_queue.task_done()
        except Exception:
            continue

def start_worker_thread():
    thread = Thread(target=worker, daemon=True)
    thread.start()
    return thread
