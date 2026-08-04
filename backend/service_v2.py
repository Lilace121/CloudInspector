import analyzer
import database
import socket
from logger import logger



def generate_report():

    logger.info("Start generating inspection report")


    host = analyzer.load_latest_report("host")

    docker = analyzer.load_latest_report("docker")

    k8s = analyzer.load_latest_report("k8s")


    host_score = analyzer.analyze_host(host)

    docker_score = analyzer.analyze_docker(docker)

    k8s_score = analyzer.analyze_k8s(k8s)


    total_score = int(

        host_score * 0.4 +

        docker_score * 0.3 +

        k8s_score * 0.3

    )


    level = analyzer.level(total_score)



    database.save_record(

        socket.gethostname(),

        host_score,

        docker_score,

        k8s_score,

        total_score,

        level

    )


    logger.info(

        f"Inspection saved, score={total_score}, level={level}"

    )


    return {

        "host_score": host_score,

        "docker_score": docker_score,

        "k8s_score": k8s_score,

        "total_score": total_score,

        "level": level,

        "saved": True

    }




def get_history():

    return database.get_history()
