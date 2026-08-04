# CloudInspector Architecture


            User
              |
              |
        Kubernetes Cluster
              |
    +---------+----------+
    |                    |
    |                    |
 CloudInspector        Prometheus
   Backend                 |
        |                  |
        |              ServiceMonitor
        |                  |
        +---------+--------+
                  |
            Alertmanager
                  |
                  |
        FastAPI Webhook Service
                  |
                  |
          Enterprise WeChat Bot

## Components

### CloudInspector Backend

Responsibilities:

- Host inspection
- Docker inspection
- Kubernetes inspection
- Metrics exposure


### Prometheus

Responsibilities:

- Metrics collection
- Time series storage
- Query service


### Alertmanager

Responsibilities:

- Alert routing
- Alert grouping
- Notification management


### Webhook Service

Responsibilities:

- Receive Alertmanager webhook
- Format alert message
- Send notification to Enterprise WeChat
