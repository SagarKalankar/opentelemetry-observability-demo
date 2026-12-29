import logging
import random
import time

from fastapi import FastAPI
from opentelemetry import metrics, trace

tracer = trace.get_tracer("orders")
orders = metrics.get_meter("orders").create_counter("orders_created")
log = logging.getLogger("orders")
log.setLevel(logging.INFO)

app = FastAPI()


@app.get("/order")
def order():
    with tracer.start_as_current_span("charge-payment"):
        time.sleep(random.uniform(0.02, 0.15))
    orders.add(1)
    log.info("order created")
    return {"ok": True}
