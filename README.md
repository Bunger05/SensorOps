# SensorOps

![CI](https://github.com/Bunger05/SensorOps/actions/workflows/ci.yaml/badge.svg)

A containerized sensor monitoring platform built to explore
platform engineering, Kubernetes, GitOps, and infrastructure
automation.

## Features

- Python Flask REST API for sensor data
- Docker containerization
- Kubernetes deployment and service discovery
- Horizontal scaling and automatic pod replacement
- Liveness and readiness probes
- CPU and memory requests and limits
- Multi-tenant namespaces and resource quotas
- Role-Based Access Control (RBAC)
- Automated GitOps synchronization using Argo CD
- Automated Docker builds and API tests using GitHub Actions
- Proposed AWS cloud architecture

## Architecture

```mermaid
flowchart TD
    A[Developer] --> B[GitHub]
    B --> C[GitHub Actions]
    C --> D[Build Docker Image]
    D --> E[API Smoke Tests]
    B --> F[Argo CD]
    F --> G[Kubernetes Cluster]
    G --> H[Platform Namespace]
    G --> I[Research Namespace]
    H --> J[SensorOps Pods]
    I --> K[SensorOps Pods]
    H --> L[Resource Quotas and RBAC]
    I --> M[Resource Quotas and RBAC]
```

## Technologies

| Technology | Purpose |
|---|---|
| Python / Flask | REST API |
| Docker | Application containerization |
| Kubernetes | Container orchestration |
| Argo CD | GitOps synchronization |
| GitHub Actions | Continuous integration |
| Linux / WSL | Development environment |
| AWS | Proposed cloud infrastructure |

## Running Locally

Build the Docker image:

```bash
docker build -t sensorops:v1 .
```

Run the application:

```bash
docker run -p 5000:5000 sensorops:v1
```

Test the health endpoint:

```bash
curl http://localhost:5000/health
```

## Kubernetes Deployment

Requires a local Kubernetes cluster with access to the
locally built sensorops:v1 image.

```bash
kubectl apply -f infra/
kubectl apply -n platform -f k8s/
kubectl apply -n research -f k8s/
```

Access the application:

```bash
kubectl port-forward -n platform svc/sensorops-service 8081:80
```

## GitOps

Argo CD monitors the Kubernetes configuration stored in GitHub.
Changes to the desired replica count are automatically
synchronized with the platform namespace.

## Continuous Integration

GitHub Actions automatically builds a Docker image, starts
a container, and tests the health and sensor data endpoints.

## AWS Architecture

A proposed AWS deployment using EKS, EC2, ECR, VPC, IAM,
and CloudWatch is documented in
[docs/aws-architecture.md](docs/aws-architecture.md).

## Current Limitations

- Sensor readings are stored in memory.
- Data is not shared between replicas.
- Container images are currently built locally for Kubernetes.
- CI validates images but does not publish them to a registry.
- AWS infrastructure is proposed, not deployed.
- Namespace isolation is demonstrated through quotas and RBAC,
  not full network or security isolation.

