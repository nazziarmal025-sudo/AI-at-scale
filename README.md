
# 🤖 AI App + Docker + Kubernetes

A production-style AI demo application built with Hugging Face Transformers, Streamlit, Docker, and Kubernetes.

## 🧠 Tech Stack

- **Hugging Face Transformers** (distilgpt2)
- **Streamlit** (UI framework)
- **Docker** (containerization)
- **Kubernetes** (orchestration)
- **Persistent Volumes** (model caching)

## 🚀 Features

- Text generation using distilgpt2
- Interactive Streamlit UI
- Dockerized containerization
- Kubernetes Deployment + Service
- Persistent volume for Hugging Face cache
- Health checks (liveness & readiness probes)
- Resource limits and HPA autoscaling

## 📁 Project Structure

```
ai-app/
├── app.py
├── requirements.txt
├── Dockerfile
└── k8s/
    ├── 00-namespace.yaml
    ├── 01-pvc.yaml
    ├── 02-deployment.yaml
    ├── 03-service.yaml
    ├── 04-ingress.yaml
    └── 05-hpa.yaml
```

## 🧪 Quick Start

### Local (Docker)

```bash
docker build -t ai-app:1.0 .
docker run -p 8501:8501 ai-app:1.0
```

Access: `http://localhost:8501`

### Kubernetes

```bash
kubectl apply -f k8s/
kubectl port-forward -n ai-demo svc/ai-app-svc 8501:80
```

Access: `http://localhost:8501`

## 💾 Persistent Model Cache

Models are cached at `/cache/huggingface` to prevent re-downloads on pod restarts.

## 📊 Autoscaling

Enable HPA for automatic scaling (1–5 replicas based on CPU):

```bash
kubectl apply -f k8s/05-hpa.yaml
```

## 🏗 Production Concepts

- Infrastructure as Code (YAML)
- Containerization & orchestration
- Resource management & self-healing
- Scalable AI workload deployment
