import json
import os
import glob
import yaml


BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)


CONFIG_FILE = os.path.join(
    BASE_DIR,
    "config",
    "config.yaml"
)


REPORT_DIR = os.path.join(
    BASE_DIR,
    "reports"
)



def load_config():

    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)



def load_latest_report(prefix):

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


    config = load_config()

    threshold = config["threshold"]


    if data["cpu_usage"] > threshold["cpu_warning"]:
        score -= 20


    if data["memory_usage"] > threshold["memory_warning"]:
        score -= 20


    if data["disk_usage"] > threshold["disk_warning"]:
        score -= 20


    if data["status"] == "critical":
        score -= 30


    return max(score,0)



def analyze_docker(data):

    score = 100

    if data is None:
        return 0


    if data["docker_service"] != "running":

        score -= 50


    abnormal = data["abnormal_count"]


    if abnormal > 0:

        score -= abnormal * 10


    return max(score,0)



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


    return max(score,0)



def level(score):

    if score >= 90:
        return "Excellent"

    elif score >= 70:
        return "Good"

    elif score >= 60:
        return "Warning"

    else:
        return "Critical"



def analyze():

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


    return {

        "host_score": host_score,

        "docker_score": docker_score,

        "k8s_score": k8s_score,

        "total_score": total_score,

        "level": level(total_score)

    }



if __name__ == "__main__":

    result = analyze()

    print(result)
