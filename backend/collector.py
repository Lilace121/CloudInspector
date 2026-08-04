import psutil
import os
import socket
import docker

from kubernetes import client, config



def get_hostname():

    return (
        os.environ.get("NODE_NAME")
        or
        os.environ.get("HOST_HOSTNAME")
        or
        socket.gethostname()
    )



def collect_host():

    return {

        "cpu": psutil.cpu_percent(interval=1),

        "memory": psutil.virtual_memory().percent,

        "disk": psutil.disk_usage("/").percent

    }



def collect_docker():

    result = {

        "total": 0,

        "running": 0,

        "error": 0

    }


    try:

        client_docker = docker.from_env()


        containers = client_docker.containers.list(
            all=True
        )


        for container in containers:


            name = container.name


            status = container.status.lower()



            # 忽略 Kubernetes 容器

            if name.startswith("POD"):

                continue



            # 忽略临时历史容器

            if name in [

                "cloudops-demo",

                "demo-nginx"

            ]:

                continue



            result["total"] += 1



            if status == "running":

                result["running"] += 1



            elif status in [

                "restarting",

                "dead"

            ]:

                result["error"] += 1



            else:

                # exited / created 等状态不影响健康

                pass



    except Exception as e:

        print(
            "docker collect error:",
            e
        )



    return result






def collect_kubernetes():


    result = {

        "nodes": 0,

        "pods": 0,

        "failed": 0

    }


    try:


        try:

            config.load_incluster_config()

        except Exception:

            config.load_kube_config()



        v1 = client.CoreV1Api()



        nodes = v1.list_node()


        result["nodes"] = len(
            nodes.items
        )



        pods = v1.list_pod_for_all_namespaces()


        result["pods"] = len(
            pods.items
        )



        for pod in pods.items:


            if not pod.status:

                continue



            phase = pod.status.phase



            if phase in [

                "Failed",

                "Pending"

            ]:

                result["failed"] += 1



            if pod.status.container_statuses:


                for container in pod.status.container_statuses:


                    if container.state:


                        waiting = container.state.waiting


                        if waiting and waiting.reason in [

                            "CrashLoopBackOff",

                            "ImagePullBackOff"

                        ]:

                            result["failed"] += 1



    except Exception as e:


        print(

            "k8s collect error:",

            e

        )


    return result





def collect_all():


    return {


        "hostname": get_hostname(),


        "host": collect_host(),


        "docker": collect_docker(),


        "kubernetes": collect_kubernetes()


    }
