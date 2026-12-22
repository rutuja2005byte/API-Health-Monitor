# API Health Monitor

A simple API monitoring project built with Flask, Prometheus, and Grafana.

![Grafana Dashboard](assets/img2.png)

## Overview

This project monitors API performance by tracking requests, errors, and response times.

![Prometheus Dashboard](assets/img1.png)

## Features

- Flask-based API
- Request and error tracking
- Response time monitoring
- Prometheus metrics collection
- Grafana dashboard support
- Docker Compose setup

## Tech Stack

- Python
- Flask
- Prometheus
- Grafana
- Docker
- Docker Compose

## Run Locally

Clone the repository:

```bash
git clone https://github.com/rutuja2005byte/API-Health-Monitor.git
cd API-Health-Monitor
```

Start the services:

```bash
docker compose up --build
```

## Access Services

| Service | URL |
|---|---|
| API | http://localhost:8000 |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |
| Metrics | http://localhost:8000/metrics |

## API Endpoints

- `/` – Check API status
- `/slow` – Simulate a slow response
- `/error` – Simulate a server error
- `/metrics` – View Prometheus metrics

## License

This project is open-source and available under the MIT License.