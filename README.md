# FastAPI Observability Demo

This project demonstrates a complete, end-to-end observability setup for a Python FastAPI service using the "three pillars": Metrics, Logs, and Traces.

The entire stack is containerized using Docker and can be run with a single command.

## Features

- **Python Service**: A simple FastAPI application with a `/process` endpoint that simulates work.
- **Metrics**: Instrumented with `prometheus-fastapi-instrumentator` to expose key metrics like request count and latency.
- **Logs**: The Python application sends logs directly to Grafana Loki for maximum reliability.
- **Traces**: Instrumented with OpenTelemetry to send detailed distributed traces to Grafana Tempo.
- **Automated Dashboard**: A pre-configured Grafana dashboard is automatically provisioned on startup, providing a single pane of glass for all observability data.
- **Controlled Errors**: The service is configured to randomly fail ~25% of the time, demonstrating how failures are captured across the entire observability stack.

## Tech Stack

- **Application**: Python 3.11, FastAPI
- **Containerization**: Docker, Docker Compose
- **Observability Stack**:
  - **Prometheus**: For metrics collection and storage.
  - **Grafana Loki**: For log aggregation.
  - **Grafana Tempo**: For distributed tracing.
  - **Grafana**: For visualization and automated dashboarding.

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

## Viewing the Dashboard

Once the stack is running and traffic is being generated, the pre-configured dashboard is available.

1.  Go to Grafana (`http://localhost:3000`).
2.  On the left menu, navigate to **Dashboards**.
3.  Click on the **FastAPI Service Dashboard**.

You will see a complete overview of the service's health, including request/error rates, latency, logs, and error logs, all in one place. For a detailed view of individual traces, you can use the **Explore -> Tempo** view.
