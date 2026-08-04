# CloudInspector Deployment Guide


## 1. 环境准备

测试环境：

- Ubuntu 22.04
- Docker
- Kubernetes
- Helm


组件：

- CloudInspector Backend
- Prometheus
- Grafana
- Alertmanager


---

# 2. 部署 CloudInspector


## 创建 Namespace

```bash
kubectl apply -f k8s/namespace.yaml
