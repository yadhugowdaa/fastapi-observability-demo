# app/main.py

import logging
import random
import time
from fastapi import FastAPI, Request, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.sdk.resources import Resource
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
import logging_loki

# --- Logging Setup (Directly to Loki) ---
handler = logging_loki.LokiHandler(
    url="http://host.docker.internal:3100/loki/api/v1/push", 
    tags={"application": "fastapi_app"},
    version="1",
)

# Get the root logger and add our Loki handler.
logger = logging.getLogger(__name__)
logger.addHandler(handler)
logger.setLevel(logging.INFO)


# --- Tracing Setup (OpenTelemetry) ---
resource = Resource(attributes={"service.name": "fastapi-monitoring-demo"})
provider = TracerProvider(resource=resource)
otlp_exporter = OTLPSpanExporter(endpoint="host.docker.internal:4317", insecure=True)
processor = BatchSpanProcessor(otlp_exporter)
provider.add_span_processor(processor)
trace.set_tracer_provider(provider)
tracer = trace.get_tracer(__name__)

# --- FastAPI Application ---
app = FastAPI()

# --- Metrics Setup (Prometheus) ---
Instrumentator().instrument(app).expose(app)

# --- API Endpoint ---
@app.get("/process")
async def process_request(request: Request):
    """
    This is our main endpoint. It simulates some work, logs information,
    and creates a trace with several spans.
    """
    with tracer.start_as_current_span("process_request") as parent_span:
        request_id = str(random.randint(1000, 9999))
        parent_span.set_attribute("http.request_id", request_id)
        
        logger.info(f"Received request {request_id}", extra={"tags": {"request_id": request_id}})

        # --- START: SIMULATED ERROR ---
        # We will now cause an error on roughly 25% of requests.
        if random.random() < 0.25:
            # Log the error before it happens
            logger.error(f"Simulating server error for request {request_id}", extra={"tags": {"request_id": request_id}})
            # Set an attribute on the trace to mark it as an error
            parent_span.set_attribute("error", True)
            # Raise an HTTP 500 error
            raise HTTPException(status_code=500, detail="Internal Server Error: The database is offline!")
        # --- END: SIMULATED ERROR ---

        db_duration = random.uniform(0.05, 0.1)
        with tracer.start_as_current_span("database_query"):
            time.sleep(db_duration)
        
        logger.info(f"Database query finished", extra={"tags": {"request_id": request_id}})

        api_duration = random.uniform(0.1, 0.25)
        with tracer.start_as_current_span("external_api_call"):
            time.sleep(api_duration)

        total_duration = db_duration + api_duration
        logger.info(f"Finished processing request", extra={"tags": {"request_id": request_id, "duration_ms": f"{total_duration*1000:.2f}"}})
        
        return {"status": "success", "request_id": request_id, "duration": total_duration}

@app.get("/")
def read_root():
    return {"message": "Service is running. Go to /process to generate data."}
