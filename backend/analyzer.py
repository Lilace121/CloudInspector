import yaml
import os

from collector import collect_all


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


CONFIG_FILE = os.path.join(
    BASE_DIR,
    "config",
    "config.yaml"
)



def load_config():

    with open(
        CONFIG_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return yaml.safe_load(f)



def analyze_host(data):

    score = 100


    config = load_config()

    threshold = config["threshold"]


    if data["cpu"] > threshold["cpu_warning"]:

        score -= 20


    if data["memory"] > threshold["memory_warning"]:

        score -= 20


    if data["disk"] > threshold["disk_warning"]:

        score -= 20


    return max(score, 0)



def analyze_docker(data):

    score = 100


    if data["error"] > 0:

        score -= data["error"] * 10


    return max(score, 0)



def analyze_k8s(data):

    score = 100


    if data["failed"] > 0:

        score -= data["failed"] * 20


    return max(score, 0)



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

    data = collect_all()


    host_score = analyze_host(
        data["host"]
    )


    docker_score = analyze_docker(
        data["docker"]
    )


    k8s_score = analyze_k8s(
        data["kubernetes"]
    )


    total_score = int(

        host_score * 0.4

        +

        docker_score * 0.3

        +

        k8s_score * 0.3

    )


    health_level = level(
        total_score
    )


    risk_level = "Normal"


    if total_score < 60:

        risk_level = "Critical"


    elif total_score < 80:

        risk_level = "Warning"



    return {

        "host_score": host_score,

        "docker_score": docker_score,

        "k8s_score": k8s_score,

        "total_score": total_score,

        "level": health_level,

        "health_level": health_level,

        "risk_level": risk_level

    }
