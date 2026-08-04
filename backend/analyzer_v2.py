import json
import os
import glob


REPORT_DIR = "../reports"



def load_latest_report(prefix):
    """
    获取最新巡检报告
    """

    files = glob.glob(
        f"{REPORT_DIR}/{prefix}_*.json"
    )


    if not files:
        return None


    latest = max(
        files,
        key=os.path.getmtime
    )


    with open(
        latest,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)




def analyze_host(data):

    score = 100


    if data is None:
        return 0


    if data["cpu_usage"] > 80:

        score -= 20


    if data["memory_usage"] > 80:

        score -= 20


    if data["disk_usage"] > 80:

        score -= 20


    if data["status"] == "critical":

        score -= 30


    return max(score, 0)




def analyze_docker(data):

    score = 100


    if data is None:

        return 0


    if data["docker_service"] != "running":

        score -= 50


    abnormal = data["abnormal_count"]


    if abnormal > 0:

        score -= abnormal * 10


    return max(score, 0)




def analyze_k8s(data):

    score = 100


    if data is None:

        return 0


    if data["node_ready"] != data["node_total"]:

        score -= 30


    if data["pod_failed"] > 0:

        score -= 30


    if data["deployment_available"] != data["deployment_total"]:

        score -= 30


    return max(score, 0)




def generate_message(host, docker, k8s):

    messages = []


    if host:

        if host["cpu_usage"] > 80:

            messages.append(
                "CPU使用率过高"
            )


        if host["memory_usage"] > 80:

            messages.append(
                "内存使用率过高"
            )


        if host["disk_usage"] > 80:

            messages.append(
                "磁盘空间不足"
            )


    if docker:

        if docker["docker_service"] != "running":

            messages.append(
                "Docker服务异常"
            )


        if docker["abnormal_count"] > 0:

            messages.append(
                f"Docker存在{docker['abnormal_count']}个异常容器"
            )



    if k8s:

        if k8s["pod_failed"] > 0:

            messages.append(
                f"Kubernetes存在{k8s['pod_failed']}个异常Pod"
            )


        if k8s["node_ready"] != k8s["node_total"]:

            messages.append(
                "Kubernetes节点状态异常"
            )


    if not messages:

        return "系统运行正常"


    return ";".join(messages)




def level(score, host=None, docker=None, k8s=None):

    # Kubernetes异常最高优先级
    if k8s:

        if k8s["pod_failed"] > 0:
            return "Critical"


        if k8s["node_ready"] != k8s["node_total"]:
            return "Warning"



    # Docker异常
    if docker:

        if docker["abnormal_count"] > 0:

            if score >= 70:
                return "Warning"

            else:
                return "Critical"



    if score >= 90:
        return "Excellent"


    elif score >= 70:
        return "Good"


    elif score >= 60:
        return "Warning"


    else:
        return "Critical"




def main():

    host = load_latest_report("host")

    docker = load_latest_report("docker")

    k8s = load_latest_report("k8s")


    host_score = analyze_host(host)

    docker_score = analyze_docker(docker)

    k8s_score = analyze_k8s(k8s)



    total_score = int(

        host_score * 0.4 +

        docker_score * 0.3 +

        k8s_score * 0.3

    )


    print("==============================")

    print(" CloudInspector Report ")

    print("==============================")


    print(
        f"Host Score: {host_score}"
    )


    print(
        f"Docker Score: {docker_score}"
    )


    print(
        f"Kubernetes Score: {k8s_score}"
    )


    print("------------------------------")


    print(
        f"Total Score: {total_score}"
    )


    print(
        f"Level: {level(total_score)}"
    )


    print(
        f"Message: {generate_message(host,docker,k8s)}"
    )



if __name__ == "__main__":

    main()
