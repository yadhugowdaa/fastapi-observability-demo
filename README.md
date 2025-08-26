# FastAPI Observability Demo

This project demonstrates a complete, end-to-end observability setup for a Python FastAPI service using the "three pillars": Metrics, Logs, and Traces.

The entire stack is containerized using Docker and can be run with a single command.

## Features

- **Python Service**: A simple FastAPI application with a `/process` endpoint that simulates work.
- **Metrics**: Instrumented with `prometheus-fastapi-instrumentator` to expose key metrics like request count and latency at the `/metrics` endpoint.
- **Logs**: The Python application sends logs directly to Grafana Loki, bypassing the Docker logging driver for maximum reliability.
- **Traces**: Instrumented with OpenTelemetry to send detailed distributed traces to Grafana Tempo.
- **Controlled Errors**: The service is configured to randomly fail ~25% of the time, demonstrating how failures are captured across the entire observability stack.

## Tech Stack

- **Application**: Python 3.11, FastAPI
- **Containerization**: Docker, Docker Compose
- **Observability Stack**:
  - **Prometheus**: For metrics collection and storage.
  - **Grafana Loki**: For log aggregation.
  - **Grafana Tempo**: For distributed tracing.
  - **Grafana**: For visualization of all metrics, logs, and traces.

## Getting Started

### Prerequisites

- Docker and Docker Compose must be installed.

### Running the Stack

1.  Clone the repository:
    ```bash
    git clone <your-repo-url>
    cd fastapi-monitoring-demo
    ```

2.  Start all services using Docker Compose:
    ```bash
    docker-compose up --build -d
    ```

3.  The services will be available at:
    - **FastAPI Service**: `http://localhost:8000`
    - **Grafana**: `http://localhost:3000` (Login: admin/admin)
    - **Prometheus**: `http://localhost:9090`

### Simulating Traffic

A simple Python script is included to generate traffic to the `/process` endpoint.

1.  Install dependencies on your local machine:
    ```bash
    pip install requests
    ```

2.  Run the script:
    ```bash
    python traffic_generator.py
    ```

## Exploring in Grafana

Once traffic is being generated, you can explore the data in Grafana (`http://localhost:3000`).

- **Metrics (Prometheus)**: Go to **Explore -> Prometheus**.
  - Request Rate: `rate(http_requests_total[1m])`
  - Error Rate (500s): `rate(http_requests_total{status_code="500"}[1m])`
  - Average Latency: `rate(http_requests_latency_seconds_sum[1m]) / rate(http_requests_latency_seconds_count[1m])`

- **Logs (Loki)**: Go to **Explore -> Loki**.
  - Query: `{application="fastapi_app"}`

- **Traces (Tempo)**: Go to **Explore -> Tempo**.
  - Click "Search" to see recent traces. Failed traces will be marked in red.
