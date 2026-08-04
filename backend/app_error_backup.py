from fastapi import FastAPI
import analyzer
import database
import socket


app = FastAPI(
    title="CloudInspector",
    description="Enterprise Server Inspection Platform"
)



@app.get("/health")
def health():

    return {
        "status":"running",
        "service":"CloudInspector"
    }




@app.get("/report")
def report():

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


    return {

        "host_score":host_score,

        "docker_score":docker_score,

        "k8s_score":k8s_score,

        "total_score":total_score,

        "level":level,

        "saved":True

    }


    @app.get("/history")
def history():

    records = database.get_history()


    return records
