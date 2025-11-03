# BookHub Kubernetes Deployment

This repository contains Kubernetes manifests for deploying the BookHub application, consisting of frontend, backend, and database services.

## Prerequisites

- Kubernetes cluster (minikube, kind, or any other Kubernetes cluster)
- kubectl configured to work with your cluster
- Ingress controller installed (for ingress configuration)

## Deployment Steps

1. Create the namespace:
```bash
kubectl apply -f namespace.yaml
```

2. Deploy the database configuration:
```bash
kubectl apply -f database/db-config.yaml
kubectl apply -f database/postgres.yaml
```

3. Deploy the backend:
```bash
kubectl apply -f backend/backend.yaml
```

4. Deploy the frontend:
```bash
kubectl apply -f frontend/frontend.yaml
```

5. Deploy the ingress:
```bash
kubectl apply -f ingress.yaml
```

## Verify Deployment

1. Check if all pods are running:
```bash
kubectl get pods -n bookhub
```

2. Check services:
```bash
kubectl get svc -n bookhub
```

3. Check ingress:
```bash
kubectl get ingress -n bookhub
```

## Accessing the Application

- If using NodePort: Access the frontend through the node's IP and the NodePort assigned
- If using Ingress: Add the following to your /etc/hosts file:
  ```
  127.0.0.1 bookhub.local
  ```
  Then access the application at http://bookhub.local

## Architecture

- Frontend: React application exposed on port 80
- Backend: REST API service on port 8080
- Database: PostgreSQL database on port 5432

## Configuration

- Database credentials are stored in Kubernetes secrets
- Database configuration is stored in ConfigMaps
- Frontend is configured to communicate with backend through service discovery
- Backend is configured to connect to database using environment variables from ConfigMap and Secrets