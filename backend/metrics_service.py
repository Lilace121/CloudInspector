from collector import collect_all
from metrics import update_metrics



def refresh_metrics(result):

    detail = collect_all()


    data = {

        "total_score": result.get(
            "total_score",
            0
        ),


        "host_score": result.get(
            "host_score",
            0
        ),


        "docker_score": result.get(
            "docker_score",
            0
        ),


        "k8s_score": result.get(
            "k8s_score",
            0
        ),


        "detail": detail

    }


    update_metrics(data)
