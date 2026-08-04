from prometheus_client import Gauge, Counter



# =========================
# 总健康评分
# =========================

cloudinspector_score = Gauge(
    "cloudinspector_score",
    "CloudInspector total score"
)



# =========================
# 子模块评分
# =========================

cloudinspector_host_score = Gauge(
    "cloudinspector_host_score",
    "Host health score"
)


cloudinspector_docker_score = Gauge(
    "cloudinspector_docker_score",
    "Docker health score"
)


cloudinspector_k8s_score = Gauge(
    "cloudinspector_k8s_score",
    "Kubernetes health score"
)



# =========================
# 主机指标
# =========================

cloudinspector_cpu_usage = Gauge(
    "cloudinspector_cpu_usage",
    "Host CPU usage"
)


cloudinspector_memory_usage = Gauge(
    "cloudinspector_memory_usage",
    "Host memory usage"
)


cloudinspector_disk_usage = Gauge(
    "cloudinspector_disk_usage",
    "Host disk usage"
)



# =========================
# Docker指标
# =========================

cloudinspector_docker_running = Gauge(
    "cloudinspector_docker_running",
    "Running docker containers"
)


cloudinspector_docker_error = Gauge(
    "cloudinspector_docker_error",
    "Docker error containers"
)



# =========================
# Kubernetes指标
# =========================

cloudinspector_k8s_nodes = Gauge(
    "cloudinspector_k8s_nodes",
    "Kubernetes nodes"
)


cloudinspector_k8s_pods = Gauge(
    "cloudinspector_k8s_pods",
    "Kubernetes pods"
)


cloudinspector_k8s_failed = Gauge(
    "cloudinspector_k8s_failed",
    "Failed kubernetes pods"
)



# =========================
# 巡检次数
# =========================

cloudinspector_inspection_total = Counter(
    "cloudinspector_inspection_total",
    "Total inspection count"
)



def update_metrics(data):


    # 总分

    cloudinspector_score.set(
        data["total_score"]
    )


    # 子评分

    cloudinspector_host_score.set(
        data["host_score"]
    )


    cloudinspector_docker_score.set(
        data["docker_score"]
    )


    cloudinspector_k8s_score.set(
        data["k8s_score"]
    )



    detail = data["detail"]



    # 主机

    cloudinspector_cpu_usage.set(
        detail["host"]["cpu"]
    )


    cloudinspector_memory_usage.set(
        detail["host"]["memory"]
    )


    cloudinspector_disk_usage.set(
        detail["host"]["disk"]
    )



    # Docker

    cloudinspector_docker_running.set(
        detail["docker"]["running"]
    )


    cloudinspector_docker_error.set(
        detail["docker"]["error"]
    )



    # Kubernetes

    cloudinspector_k8s_nodes.set(
        detail["kubernetes"]["nodes"]
    )


    cloudinspector_k8s_pods.set(
        detail["kubernetes"]["pods"]
    )


    cloudinspector_k8s_failed.set(
        detail["kubernetes"]["failed"]
    )



    # 巡检次数增加

    cloudinspector_inspection_total.inc()
