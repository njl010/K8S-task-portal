# K8S-task-portal

# K8s 3-Tier Task Portal (Starter Application)

Starter application source code for the **Kubernetes on Minikube** practical project.

## Architecture
- **Frontend (`frontend/`):** Static HTML/JS UI served via Nginx (`port 80`).
- **Backend (`backend/`):** Python Flask REST API (`port 5000`) with `/api/health`, `/api/tasks`, and `/api/stress` endpoints.
- **Database:** Redis (`port 6379`) configured via `REDIS_HOST` and `REDIS_PORT` environment variables.

## Quick Start: Build Images in Minikube

1. Clone this repository:
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/k8s-task-portal.git
   cd k8s-task-portal
