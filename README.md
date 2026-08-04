# CloudInspector

## 云原生 Kubernetes 智能巡检与监控告警平台

CloudInspector 是一个基于 Kubernetes 构建的云原生运维巡检与监控告警平台。

通过采集 Linux 主机、Docker 容器以及 Kubernetes 集群状态信息，结合 Prometheus + Grafana 实现可视化监控，并通过 Alertmanager + 企业微信机器人实现异常告警通知。

---
## 项目架构
详细架构说明：

[查看 CloudInspector Architecture](docs/architecture.md)
             +----------------+
             |   Kubernetes   |
             |    Cluster     |
             +-------+--------+
                     |
                     |
          +----------+----------+
          |                     |
    CloudInspector        Prometheus
      Backend                 |
          |                   |
          |              ServiceMonitor
          |                   |
          +----------+--------+
                     |
                Alertmanager
                     |
                     |
          FastAPI Webhook
                     |
                     |
              企业微信通

---

## 技术栈

### 后端

- Python
- FastAPI
- Uvicorn

### 容器化

- Docker
- Kubernetes

### 监控体系

- Prometheus
- Grafana
- Alertmanager
- Prometheus Operator

### 云原生组件

- ServiceMonitor
- PrometheusRule
- Kubernetes RBAC
- ConfigMap
- Secret

### 通知

- 企业微信机器人 Webhook

---

## 核心功能

### 1. Kubernetes 巡检

支持：

- Node 状态检测
- Pod 状态检测
- Failed Pod 检测
- Kubernetes 资源统计


### 2. Docker 健康检测

支持：

- Docker 服务状态
- 运行容器数量
- 异常容器检测


### 3. 主机资源监控

采集：

- CPU 使用率
- 内存使用率
- 磁盘使用率


### 4. Prometheus 监控

通过 `/metrics` 暴露指标：

例如：
cloudinspector_score
cloudinspector_cpu_usage
cloudinspector_memory_usage
cloudinspector_k8s_failed

Prometheus 通过 ServiceMonitor 自动发现服务。


### 5. 自动告警

基于 PrometheusRule 定义告警规则：

例如：

- CPU 使用率过高
- Kubernetes Pod 异常
- 服务不可用


告警流程：

Prometheus
    |
    v
Alertmanager
    |
    v
FastAPI Webhook
    |
    v
企业微信

---

## Kubernetes 部署结构

CloudInspector
├── backend
│   ├── app.py
│   ├── collector.py
│   ├── analyzer.py
│   └── metrics.py
│
├── webhook
│   └── app.py
│
├── docker
│   └── Dockerfile
│
├── k8s
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── servicemonitor.yaml
│   └── rbac.yaml
│
└── monitoring
    ├── prometheus-rule.yaml
    ├── alertmanager-config.yaml
    └── cloudinspector-dashboard.json

---

## 部署环境

测试环境：

- Ubuntu 22.04
- Kubernetes
- Docker
- Helm


监控组件：

- kube-prometheus-stack


---

## 项目效果

实现：

✅ Kubernetes 云原生部署  
✅ Prometheus 指标采集  
✅ Grafana 可视化监控  
✅ Alertmanager 告警路由  
✅ 企业微信实时通知  
✅ 自动化运维巡检  


---

## 后续优化

- 增加用户认证
- 增加 Web 管理页面
- 接入 CI/CD 自动发布
- 支持多 Kubernetes 集群管理
---

## 项目运行效果

### Grafana 监控面板

> 展示 CloudInspector 主机、Docker、Kubernetes 健康指标。


### 企业微信告警通知

> Alertmanager 触发告警后，通过 Webhook 服务推送企业微信。


### Kubernetes 部署状态

> CloudInspector 服务运行于 Kubernetes 集群中。
